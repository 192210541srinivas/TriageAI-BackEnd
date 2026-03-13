from fastapi import FastAPI, Depends, HTTPException, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from database import SessionLocal, engine
from models import Base, User, Patient, PatientVitals, DoctorPatientHistory, Hospital, PatientActionLog
from schemas import (
    UserCreate, LoginRequest, PatientCreate, VitalsCreate,
    ForgotPasswordEmailRequest, UserProfile, UpdateProfileRequest, ChangePasswordRequest, UpdateStaffRequest  
) 
import re
from sqlalchemy import func
from case_classification import classify_case
from fastapi_mail import FastMail, MessageSchema, ConnectionConfig
import os
import shutil
import uuid
from fastapi.staticfiles import StaticFiles
import json
from sqlalchemy import text
import requests
from apscheduler.schedulers.background import BackgroundScheduler
from datetime import datetime, timedelta
from models import Notification
from schemas import NotificationCreate, NotificationResponse
from sqlalchemy.orm import joinedload


# ---------------- EMAIL CONFIG ----------------
conf = ConnectionConfig(
    MAIL_USERNAME="srinivasvellaturi61@gmail.com",
    MAIL_PASSWORD="vatz jsgj zwmp ucql",
    MAIL_FROM="srinivasvellaturi61@gmail.com",
    MAIL_PORT=587,
    MAIL_SERVER="smtp.gmail.com",
    MAIL_STARTTLS=True,
    MAIL_SSL_TLS=False
)

# ---------------- APP INIT ----------------
app = FastAPI()

app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")


# ✅ Add CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_DIR = "uploads"
BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def validate_password(password: str):
    if len(password) < 8:
        raise HTTPException(
            status_code=400,
            detail="Password must be at least 8 characters long"
        )

    if not re.search(r"[A-Za-z]", password):
        raise HTTPException(
            status_code=400,
            detail="Password must contain at least one letter"
        )

    if not re.search(r"\d", password):
        raise HTTPException(
            status_code=400,
            detail="Password must contain at least one number"
        )

    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        raise HTTPException(
            status_code=400,
            detail="Password must contain at least one special character"
        )


def check_admin_escalation(hospital_id: int, db: Session):

    total_doctors = db.query(User).filter(
        User.hospital_id == hospital_id,
        User.role == "doctor"
    ).count()

    busy_doctors = db.query(User).filter(
        User.hospital_id == hospital_id,
        User.role == "doctor",
        User.status == "BUSY"
    ).count()

    critical_cases = db.query(Patient).filter(
        Patient.hospital_id == hospital_id,
        Patient.status == "WAITING",
        Patient.case_type == "CRITICAL"
    ).count()

    if total_doctors > 0 and total_doctors == busy_doctors and critical_cases > 0:

        admin = db.query(User).filter(
            User.hospital_id == hospital_id,
            User.role == "admin"
        ).first()

        if not admin:
            return

        # 🛑 Prevent duplicate escalation spam
        existing = db.query(Notification).filter(
            Notification.receiver_id == admin.id,
            Notification.type == "ESCALATION",
            Notification.status == "UNREAD"
        ).first()

        if existing:
            return

        notification = Notification(
            sender_id=admin.id,
            receiver_id=admin.id,
            type="ESCALATION",
            message=f"All doctors are busy! {critical_cases} critical cases waiting.",
            status="UNREAD"
        )

        db.add(notification)
        db.commit()


        
# ---------------- DB DEPENDENCY ----------------
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ---------------- HOME ----------------
@app.get("/")
def home():
    return {"message": "TriageAI Backend Running"}

# ================= USER MODULE =================

# ---------------- REGISTER ----------------
@app.post("/register")
def register(data: UserCreate, db: Session = Depends(get_db)):

    # 🔹 If Admin and hospital_id not provided → create hospital automatically
    if data.role == "admin" and data.hospital_id is None:
        new_hospital = Hospital(name=f"{data.name} Hospital")
        db.add(new_hospital)
        db.commit()
        db.refresh(new_hospital)

        hospital_id = new_hospital.id
    else:
        hospital_id = data.hospital_id

    user = User(
        name=data.name,
        email=data.email,
        role=data.role,
        password=data.password,
        phone=data.phone,
        license_number=data.license_number,
        department=data.department,
        joined_date=data.joined_date,
        hospital_id=hospital_id,
        status="ACTIVE",
        is_approved=False
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return {"message": "User registered successfully"}

# ---------------- LOGIN ----------------
@app.post("/login")
def login(data: LoginRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == data.email).first()

    if not user or user.password != data.password:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    if data.role and user.role.lower() != data.role.lower():
        raise HTTPException(status_code=403, detail="Role mismatch")

    return {"status": True, "user": {"id": user.id, "name": user.name, "role": user.role, "status": user.status}}

# ---------------- FORGOT PASSWORD ----------------
@app.post("/forgot-password/send-password")
async def send_password(data: ForgotPasswordEmailRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == data.email).first()
    if not user:
        raise HTTPException(status_code=404, detail="Email not registered")

    message = MessageSchema(
        subject="TriageAI Password Recovery",
        recipients=[data.email],
        body=f"Your password is: {user.password}",
        subtype="plain"
    )

    await FastMail(conf).send_message(message)
    return {"status": True, "message": "Password sent to email"}

# ---------------- GET PROFILE ----------------
@app.get("/profile/{user_id}", response_model=UserProfile)
def get_profile(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

# ---------------- UPDATE PROFILE ----------------
@app.put("/profile/{user_id}")
def update_profile(user_id: int, data: UpdateProfileRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    if data.name is not None:
        user.name = data.name

    if data.email is not None:
        existing = db.query(User).filter(User.email == data.email).first()
        if existing and existing.id != user_id:
            raise HTTPException(status_code=400, detail="Email already in use")
        user.email = data.email

    if data.phone is not None:
        user.phone = data.phone

    if data.address is not None:
        user.address = data.address

    db.commit()
    db.refresh(user)

    return {
        "status": True,
        "message": "Profile updated successfully",
        "user": {
            "id": user.id,
            "name": user.name,
            "email": user.email,
            "phone": user.phone,
            "address": user.address
        }
    }

# ---------------- UPLOAD PROFILE PHOTO ----------------
@app.post("/profile/{user_id}/upload-photo")
def upload_photo(user_id: int, file: UploadFile = File(...), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    os.makedirs(UPLOAD_DIR, exist_ok=True)

    filename = f"{uuid.uuid4()}_{file.filename}"
    file_path = os.path.join(UPLOAD_DIR, filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # ✅ Save relative path
    user.profile_photo = f"/uploads/{filename}"
    db.commit()

    return {
        "status": True,
        "photo_url": f"http://localhost:8000/uploads/{filename}"
    }

# ================= PATIENT MODULE =================

# ---------------- ADD PATIENT ----------------
@app.post("/patients/add")
def add_patient(data: PatientCreate, admin_id: int, db: Session = Depends(get_db)):
    print(f"DEBUG: add_patient check. admin_id={admin_id}")
    print(f"DEBUG: payload data={data.dict()}")

    try:
        if db.query(Patient).filter(Patient.email == data.email).first():
            print(f"DEBUG: Email already exists: {data.email}")
            raise HTTPException(status_code=400, detail="Patient email already exists")

        # 🧠 Run AI Classification
        print("DEBUG: Calling classify_case")
        ai = classify_case({
            "age": data.age,
            "systolic": data.systolic,
            "diastolic": data.diastolic,
            "heart_rate": data.heart_rate,
            "spo2": data.spo2,
            "temperature": data.temperature,
            "respiratory_rate": data.respiratory_rate,
            "symptoms": data.symptoms,
            "medical_conditions": data.medical_conditions,
            "trauma_types": data.trauma_types,
            "avpu": data.avpu
        })
        print(f"DEBUG: AI Result={ai}")

        # Convert lists to JSON string
        patient_data = data.dict()
        patient_data["symptoms"] = json.dumps(patient_data.get("symptoms") or [])
        patient_data["trauma_types"] = json.dumps(patient_data.get("trauma_types") or [])
        patient_data["medical_conditions"] = json.dumps(patient_data.get("medical_conditions") or [])

        admin = db.query(User).filter(User.id == admin_id).first()
        if not admin:
            print(f"DEBUG: Admin ID {admin_id} not found")
            raise HTTPException(status_code=404, detail="User not found")

        patient = Patient(
            **patient_data,
            case_type=ai["case_type"],
            hospital_id=admin.hospital_id,
            paramedic_id=admin.id,
            ai_risk_score=ai["risk_score"],
            status="WAITING"
        )

        db.add(patient)
        db.commit()
        db.refresh(patient)
        print(f"DEBUG: Patient added with ID {patient.id}")

        if patient.case_type == "CRITICAL":
            check_admin_escalation(patient.hospital_id, db)

        return {
            "status": True,
            "patient_id": patient.id,
            "case_type": ai["case_type"],
            "risk_score": ai["risk_score"],
            "probabilities": ai["probabilities"],
            "explanation": ai["explanation"]
        }
    except Exception as e:
        print(f"DEBUG: add_patient CRASH: {str(e)}")
        if isinstance(e, HTTPException):
            raise e
        raise HTTPException(status_code=500, detail=str(e))

# ---------------- CLASSIFY PATIENT (PRE-SUBMISSION) ----------------
@app.post("/patients/classify")
def classify_patient(data: PatientClassifyRequest):
    try:
        ai = classify_case({
            "age": data.age,
            "systolic": data.systolic,
            "diastolic": data.diastolic,
            "heart_rate": data.heart_rate,
            "spo2": data.spo2,
            "temperature": data.temperature,
            "respiratory_rate": data.respiratory_rate,
            "symptoms": data.symptoms,
            "medical_conditions": data.medical_conditions,
            "trauma_types": data.trauma_types,
            "avpu": data.avpu
        })
        
        return {
            "status": True,
            "case_type": ai["case_type"],
            "risk_score": ai["risk_score"],
            "explanation": ai["explanation"]
        }
    except Exception as e:
        print(f"Classification error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

# ---------------- ADD VITALS ----------------
@app.post("/vitals/add")
def add_vitals(
    patient_id: int,
    paramedic_id: int,
    data: VitalsCreate,
    db: Session = Depends(get_db)
):

    patient = db.query(Patient).filter(Patient.id == patient_id).first()

    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")

    if patient.paramedic_id != paramedic_id:
        raise HTTPException(status_code=403, detail="Not your patient")

    # ✅ Save history
    new_vitals = PatientVitals(
        patient_id=patient_id,
        systolic=data.systolic,
        diastolic=data.diastolic,
        heart_rate=data.heart_rate,
        temperature=data.temperature,
        spo2=data.spo2,
        respiratory_rate=data.respiratory_rate
    )

    db.add(new_vitals)

    # ✅ Update latest snapshot
    patient.systolic = data.systolic
    patient.diastolic = data.diastolic
    patient.heart_rate = data.heart_rate
    patient.temperature = data.temperature
    patient.spo2 = data.spo2
    patient.respiratory_rate = data.respiratory_rate

    db.commit()

    return {
        "status": True,
        "message": "Vitals recorded successfully"
    }


# ---------------- LATEST VITALS + AI ----------------
@app.get("/vitals/latest/{patient_id}")
def latest_vitals(patient_id: int, db: Session = Depends(get_db)):

    vitals = db.query(PatientVitals).filter(
        PatientVitals.patient_id == patient_id
    ).order_by(PatientVitals.recorded_at.desc()).first()

    if not vitals:
        raise HTTPException(status_code=404, detail="No vitals found")

    return {
        "patient_id": patient_id,
        "bp": f"{vitals.systolic}/{vitals.diastolic}",
        "heart_rate": vitals.heart_rate,
        "temperature": vitals.temperature,
        "spo2": vitals.spo2,
        "respiratory_rate": vitals.respiratory_rate,
        "recorded_at": vitals.recorded_at
    }

@app.get("/patients/{patient_id}/vitals-history")
def vitals_history(patient_id: int, db: Session = Depends(get_db)):

    vitals = db.query(PatientVitals).filter(
        PatientVitals.patient_id == patient_id
    ).order_by(PatientVitals.recorded_at.desc()).all()

    return [
        {
            "id": v.id,
            "bp": f"{v.systolic}/{v.diastolic}",
            "heart_rate": v.heart_rate,
            "temperature": v.temperature,
            "spo2": v.spo2,
            "respiratory_rate": v.respiratory_rate,
            "recorded_at": v.recorded_at
        }
        for v in vitals
    ]

# ---------------- GET ACTION LOGS ----------------
@app.get("/patients/{patient_id}/action-logs")
def get_action_logs(patient_id: int, db: Session = Depends(get_db)):
    logs = db.query(PatientActionLog).filter(
        PatientActionLog.patient_id == patient_id
    ).order_by(PatientActionLog.created_at.desc()).all()

    return [
        {
            "id": log.id,
            "patient_id": log.patient_id,
            "doctor_id": log.doctor_id,
            "action_type": log.action_type,
            "notes": log.notes,
            "created_at": log.created_at
        }
        for log in logs
    ]

# ---------------- DASHBOARD ----------------


@app.get("/dashboard/priority")
def doctor_waiting_dashboard(doctor_id: int, db: Session = Depends(get_db)):

    doctor = db.query(User).filter(
        User.id == doctor_id,
        User.role == "doctor"
    ).first()

    if not doctor:
        raise HTTPException(status_code=404, detail="Doctor not found")

    patients = db.query(Patient)\
        .options(joinedload(Patient.paramedic))\
        .filter(
            Patient.status == "WAITING",
            Patient.hospital_id == doctor.hospital_id
        ).all()

    import json

    def safe_json_load(value):
        try:
            return json.loads(value) if value else []
        except:
            return []

    def serialize_patient(p):
        return {
            "id": p.id,
            "full_name": p.full_name,
            "age": p.age,
            "gender": p.gender,
            "phone": p.phone,
            "address": p.address,
            "chief_complaint": p.chief_complaint,

            # 🔥 VITALS
            "systolic": p.systolic,
            "diastolic": p.diastolic,
            "heart_rate": p.heart_rate,
            "temperature": p.temperature,
            "spo2": p.spo2,
            "respiratory_rate": p.respiratory_rate,

            # 🔥 JSON fields
            "medical_conditions": safe_json_load(p.medical_conditions),
            "symptoms": safe_json_load(p.symptoms),
            "trauma_types": safe_json_load(p.trauma_types),

            "case_type": p.case_type,
            "ai_risk_score": p.ai_risk_score,
            "status": p.status,

            "paramedic_id": p.paramedic_id,
            "paramedic_name": p.paramedic.name if p.paramedic else None,
            "created_at": p.created_at
        }

    return {
        "critical": [serialize_patient(p) for p in patients if p.case_type == "CRITICAL"],
        "urgent": [serialize_patient(p) for p in patients if p.case_type == "URGENT"],
        "non-urgent": [serialize_patient(p) for p in patients if p.case_type == "NON-URGENT"]
    }


# ---------------- DOCTOR ACTION ----------------
@app.post("/doctor/take-action")
def take_action(
    doctor_id: int,
    patient_id: int,
    action_type: str,
    notes: str = None,
    db: Session = Depends(get_db)
):

    patient = db.query(Patient).filter(Patient.id == patient_id).first()

    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")

    if patient.assigned_doctor_id != doctor_id:
        raise HTTPException(status_code=403, detail="Not your patient")

    paramedic_id = patient.paramedic_id

    # 🔥 Create timeline log
    timeline_log = PatientActionLog(
        patient_id=patient_id,
        doctor_id=doctor_id,
        action_type=action_type,
        notes=notes
    )
    db.add(timeline_log)

    # ===============================
    # 1️⃣ BEGIN ASSESSMENT
    # ===============================
    if action_type == "BEGIN_ASSESSMENT":

        notification = Notification(
            sender_id=doctor_id,
            receiver_id=paramedic_id,
            patient_id=patient_id,
            type="ASSESSMENT",
            message="Doctor requested updated vitals",
            status="UNREAD"
        )
        db.add(notification)

    # ===============================
    # 2️⃣ MEDICATION
    # ===============================
    elif action_type == "MEDICATION":

        notification = Notification(
            sender_id=doctor_id,
            receiver_id=paramedic_id,
            patient_id=patient_id,
            type="MEDICATION",
            message=notes,
            status="UNREAD"
        )
        db.add(notification)

    # ===============================
    # 3️⃣ TEST
    # ===============================
    elif action_type == "TEST":

        notification = Notification(
            sender_id=doctor_id,
            receiver_id=paramedic_id,
            patient_id=patient_id,
            type="TEST",
            message=notes,
            status="UNREAD"
        )
        db.add(notification)

    # ===============================
    # 4️⃣ DISCHARGE
    # ===============================
    elif action_type == "DISCHARGE":

        case_code = f"T{str(patient.id).zfill(3)}"

        history = DoctorPatientHistory(
            doctor_id=doctor_id,
            patient_id=patient_id,
            case_code=case_code,
            case_type=patient.case_type,
            ai_risk_score=patient.ai_risk_score,
            outcome="DISCHARGED"
        )

        db.add(history)
        patient.status = "COMPLETED"

    else:
        raise HTTPException(status_code=400, detail="Invalid action type")

    db.commit()

    return {
        "status": True,
        "action": action_type,
        "patient_status": patient.status
    }



# ---------------- CHANGE PASSWORD ----------------
@app.put("/profile/{user_id}/change-password")
def change_password(
    user_id: int,
    data: ChangePasswordRequest,
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(User.id == user_id).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    # 1️⃣ Verify old password
    if user.password != data.old_password:
        raise HTTPException(status_code=400, detail="Old password is incorrect")

    # 2️⃣ Check new & confirm password match
    if data.new_password != data.confirm_password:
        raise HTTPException(status_code=400, detail="New passwords do not match")

    # 3️⃣ Prevent reuse
    if data.old_password == data.new_password:
        raise HTTPException(status_code=400, detail="New password must be different")

    # 🔥 4️⃣ Validate new password strength
    validate_password(data.new_password)

    # 5️⃣ Update password
    user.password = data.new_password
    db.commit()

    return {
        "status": True,
        "message": "Password changed successfully"
    }


# ---------------- ADMIN ADD USER ----------------
@app.post("/admin/add-user")
def admin_add_user(admin_id: int, user: UserCreate, db: Session = Depends(get_db)):

    admin = db.query(User).filter(
        User.id == admin_id,
        User.role == "admin"
    ).first()

    if not admin:
        raise HTTPException(status_code=403, detail="Only admin allowed")

    if user.role.lower() not in ["doctor", "paramedic"]:
        raise HTTPException(status_code=400, detail="Invalid role")

    if db.query(User).filter(User.email == user.email).first():
        raise HTTPException(status_code=400, detail="Email already exists")

    validate_password(user.password)

    new_user = User(
        name=user.name,
        email=user.email,
        role=user.role,
        password=user.password,
        phone=user.phone,
        license_number=user.license_number,
        department=user.department,
        joined_date=user.joined_date,
        hospital_id=admin.hospital_id,
        status="ACTIVE",
        is_approved=False
    )

    db.add(new_user)
    db.commit()

    return {"status": True, "message": "User created successfully"}

# ---------------- PATIENT ASSIGNED ----------------
@app.post("/doctor/assign")
def assign_patient(doctor_id: int, patient_id: int, db: Session = Depends(get_db)):

    doctor = db.query(User).filter(
        User.id == doctor_id,
        User.role == "doctor"
    ).first()

    if not doctor:
        raise HTTPException(status_code=404, detail="Doctor not found")

    if doctor.status == "BUSY":
        raise HTTPException(status_code=400, detail="Doctor is currently busy")

    patient = db.query(Patient).filter(Patient.id == patient_id).first()

    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")

    if patient.status != "WAITING":
        raise HTTPException(status_code=400, detail="Patient already assigned")

    if doctor.hospital_id != patient.hospital_id:
        raise HTTPException(status_code=403, detail="Cross-hospital access denied")

    # ✅ Assign patient
    patient.assigned_doctor_id = doctor_id
    patient.status = "IN_TREATMENT"

    # 🔥 Doctor becomes BUSY
    doctor.status = "BUSY"

    db.commit()

    # 🔴 NOW check escalation
    check_admin_escalation(doctor.hospital_id, db)

    return {
        "status": True,
        "message": "Patient assigned successfully",
        "doctor_status": doctor.status
    }


@app.post("/doctor/toggle-status")
def toggle_doctor_status(doctor_id: int, db: Session = Depends(get_db)):

    doctor = db.query(User).filter(
        User.id == doctor_id,
        User.role == "doctor"
    ).first()

    if not doctor:
        raise HTTPException(status_code=404, detail="Doctor not found")

    doctor.status = "ACTIVE" if doctor.status == "BUSY" else "BUSY"

    db.commit()

    return {
        "status": True,
        "new_status": doctor.status
    }





@app.get("/doctor/history/{doctor_id}")
def get_doctor_history(doctor_id: int, db: Session = Depends(get_db)):

    results = db.query(
        DoctorPatientHistory,
        Patient.full_name,
        Patient.status
    ).join(
        Patient,
        Patient.id == DoctorPatientHistory.patient_id
    ).filter(
        DoctorPatientHistory.doctor_id == doctor_id,
        Patient.status == "COMPLETED"   # ✅ Only completed
    ).order_by(
        DoctorPatientHistory.created_at.desc()
    ).all()

    return [
        {
            "id": history.id,
            "doctor_id": history.doctor_id,
            "patient_id": history.patient_id,
            "case_code": history.case_code,
            "case_type": history.case_type,
            "ai_risk_score": history.ai_risk_score,
            "outcome": history.outcome,
            "created_at": history.created_at,
            "patient_name": patient_name
        }
        for history, patient_name, status in results
    ]


# ---------------- Endpoint: Complete Case ----------------
@app.post("/doctor/complete")
def complete_case(doctor_id: int, patient_id: int, db: Session = Depends(get_db)):

    patient = db.query(Patient).filter(Patient.id == patient_id).first()
    doctor = db.query(User).filter(User.id == doctor_id).first()

    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")

    patient.status = "COMPLETED"
    doctor.status = "ACTIVE"

    db.commit()
    db.refresh(patient)

    if patient.assigned_doctor_id != doctor_id:
        raise HTTPException(status_code=403, detail="Not assigned to this doctor")

    return {
        "status": True,
        "patient_status": patient.status
    }

# ---------------- Update Availability on Assign ----------------
@app.get("/admin/pending-cases/{admin_id}")
def pending_cases(admin_id: int, db: Session = Depends(get_db)):

    admin = db.query(User).filter(
        User.id == admin_id,
        User.role == "admin"
    ).first()

    if not admin:
        raise HTTPException(status_code=403, detail="Access denied")

    critical_patients = db.query(Patient).filter(
        Patient.status == "WAITING",
        Patient.case_type == "CRITICAL",
        Patient.hospital_id == admin.hospital_id
    ).all()

    import json

    def safe_json_load(value):
        try:
            return json.loads(value) if value else []
        except:
            return []

    return {
        "critical": [
            {
                "id": p.id,
                "full_name": p.full_name,
                "age": p.age,
                "gender": p.gender,
                "ai_risk_score": p.ai_risk_score,
                "chief_complaint": p.chief_complaint,

                # 🔥 ADD VITALS
                "systolic": p.systolic,
                "diastolic": p.diastolic,
                "heart_rate": p.heart_rate,
                "temperature": p.temperature,
                "spo2": p.spo2,
                "respiratory_rate": p.respiratory_rate,

                # 🔥 Optional JSON fields
                "medical_conditions": safe_json_load(p.medical_conditions),
                "symptoms": safe_json_load(p.symptoms),
                "trauma_types": safe_json_load(p.trauma_types)
            }
            for p in critical_patients
        ]
    }

@app.get("/admin/patient-detail/{patient_id}")
def get_patient_detail(patient_id: int, db: Session = Depends(get_db)):
    patient = db.query(Patient).filter(Patient.id == patient_id).first()
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")
    
    import json
    def safe_json_load(value):
        try:
            return json.loads(value) if value else []
        except:
            return []

    return {
        "id": patient.id,
        "full_name": patient.full_name,
        "age": patient.age,
        "gender": patient.gender,
        "phone": patient.phone,
        "address": patient.address,
        "email": patient.email,
        "chief_complaint": patient.chief_complaint,
        "systolic": patient.systolic,
        "diastolic": patient.diastolic,
        "heart_rate": patient.heart_rate,
        "temperature": patient.temperature,
        "spo2": patient.spo2,
        "respiratory_rate": patient.respiratory_rate,
        "avpu": patient.avpu,
        "symptoms": safe_json_load(patient.symptoms),
        "trauma_types": safe_json_load(patient.trauma_types),
        "medical_conditions": safe_json_load(patient.medical_conditions),
        "medications": safe_json_load(patient.medications),
        "allergies": safe_json_load(patient.allergies),
        "case_type": patient.case_type,
        "ai_risk_score": patient.ai_risk_score,
        "status": patient.status,
        "assigned_doctor_id": patient.assigned_doctor_id,
        "paramedic_name": patient.paramedic.name if patient.paramedic else "Unknown",
        "created_at": patient.created_at if hasattr(patient, 'created_at') else None
    }

# ---------------- Admin Sees Available Doctors ----------------
@app.get("/admin/available-external-doctors/{admin_id}")
def available_external_doctors(admin_id: int, db: Session = Depends(get_db)):

    admin = db.query(User).filter(
        User.id == admin_id,
        User.role == "admin"
    ).first()

    if not admin:
        raise HTTPException(status_code=403, detail="Access denied")

    external_doctors = db.query(User).filter(
        User.role == "doctor",
        User.hospital_id != admin.hospital_id,
        User.status == "ACTIVE"
    ).all()

    return external_doctors



# ---------------- Admin Assigns Patient to Nearby Doctor ----------------
@app.post("/admin/assign-case")
def admin_assign_case(admin_id: int, patient_id: int, doctor_id: int, db: Session = Depends(get_db)):

    admin = db.query(User).filter(User.id == admin_id, User.role == "admin").first()
    patient = db.query(Patient).filter(Patient.id == patient_id).first()
    doctor = db.query(User).filter(User.id == doctor_id, User.role == "doctor").first()

    if not admin or not patient or not doctor:
        raise HTTPException(status_code=404, detail="Invalid data")

    if patient.status != "WAITING":
        raise HTTPException(status_code=400, detail="Patient not available")

    # 🔔 Only create notification (DO NOT ASSIGN YET)
    notification = Notification(
        sender_id=admin.id,
        receiver_id=doctor.id,
        patient_id=patient.id,
        type="CASE_ASSIGNMENT",
        message="Admin wants to assign this case to you",
        status="UNREAD",
        action="PENDING"
    )

    db.add(notification)
    db.commit()
    db.refresh(notification)

    # Push
    if doctor.device_token:
        send_push_notification(
            doctor.device_token,
            "Case Assignment Request",
            "Please accept or reject the case"
        )

    return {
        "status": True,
        "message": "Assignment request sent",
        "notification_id": notification.id
    }


@app.post("/doctor/accept-case")
def accept_case(notification_id: int, doctor_id: int, db: Session = Depends(get_db)):

    notification = db.query(Notification).filter(
        Notification.id == notification_id
    ).first()

    if not notification:
        raise HTTPException(status_code=404, detail="Notification not found")

    if notification.receiver_id != doctor_id:
        raise HTTPException(status_code=403, detail="Not authorized")

    if notification.action != "PENDING":
        raise HTTPException(status_code=400, detail="Already processed")

    # ⏰ Expiry Check (2 minutes)
    if datetime.utcnow() - notification.created_at > timedelta(minutes=2):
        notification.action = "EXPIRED"
        notification.status = "READ"
        db.commit()
        raise HTTPException(status_code=400, detail="Assignment expired")

    patient = db.query(Patient).filter(
        Patient.id == notification.patient_id
    ).first()

    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")

    if patient.status != "WAITING":
        raise HTTPException(status_code=400, detail="Patient already assigned")

    doctor = db.query(User).filter(
        User.id == doctor_id,
        User.role == "doctor"
    ).first()

    if not doctor:
        raise HTTPException(status_code=404, detail="Doctor not found")

    # 🔥 STATE TRANSITIONS

    # Assign doctor
    patient.assigned_doctor_id = doctor_id
    patient.status = "IN_TREATMENT"

    # Doctor becomes BUSY
    doctor.status = "BUSY"

    # Update notification
    notification.action = "ACCEPTED"
    notification.status = "READ"

    # ✅ ALSO mark any other pending assignment notifications for this patient as READ/ACCEPTED
    # This prevents the overlay from reappearing if multiple assignments were sent
    db.query(Notification).filter(
        Notification.patient_id == patient.id,
        Notification.type == "CASE_ASSIGNMENT",
        Notification.action == "PENDING"
    ).update({
        "status": "READ",
        "action": "ACCEPTED"
    }, synchronize_session=False)

    db.commit()

    return {
        "status": True,
        "message": "Case accepted successfully",
        "patient_status": patient.status,
        "doctor_status": doctor.status
    }


# ---------------- Admin Approves External Doctor ----------------
@app.post("/admin/approve-doctor")
def approve_doctor(admin_id: int, doctor_id: int, db: Session = Depends(get_db)):

    admin = db.query(User).filter(
        User.id == admin_id,
        User.role == "admin"
    ).first()

    doctor = db.query(User).filter(
        User.id == doctor_id,
        User.role == "doctor"
    ).first()

    if not admin or not doctor:
        raise HTTPException(status_code=404, detail="Invalid admin or doctor")

    # Approve only if doctor belongs to different hospital
    if doctor.hospital_id == admin.hospital_id:
        raise HTTPException(status_code=400, detail="Doctor is internal")

    doctor.is_approved = 1
    db.commit()

    return {"status": True, "message": "External doctor approved"}


@app.get("/admin/internal-doctors")
def get_internal_doctors(admin_id: int, db: Session = Depends(get_db)):

    admin = db.query(User).filter(User.id == admin_id).first()

    doctors = db.query(User).filter(
        User.role == "doctor",
        User.hospital_id == admin.hospital_id
    ).all()

    return doctors


@app.get("/admin/external-doctors")
def get_external_doctors(admin_id: int, db: Session = Depends(get_db)):

    admin = db.query(User).filter(User.id == admin_id).first()

    doctors = db.query(User).filter(
        User.role == "doctor",
        User.hospital_id != admin.hospital_id
    ).all()

    return doctors


@app.get("/admin/search-nearby-doctors")
def search_nearby_doctors(
    admin_id: int,
    lat: float,
    lng: float,
    radius_km: float = 10,
    db: Session = Depends(get_db)
):

    # ✅ Check admin
    admin = db.query(User).filter(
        User.id == admin_id,
        User.role == "admin"
    ).first()

    if not admin:
        raise HTTPException(status_code=403, detail="Invalid admin")

    # ✅ Distance + ACTIVE filter
    query = text("""
        SELECT *,
        (
            6371 * ACOS(
                COS(RADIANS(:lat)) *
                COS(RADIANS(latitude)) *
                COS(RADIANS(longitude) - RADIANS(:lng)) +
                SIN(RADIANS(:lat)) *
                SIN(RADIANS(latitude))
            )
        ) AS distance
        FROM users
        WHERE role = 'doctor'
        AND status = 'ACTIVE'
        AND hospital_id != :admin_hospital
        AND latitude IS NOT NULL
        AND longitude IS NOT NULL
        HAVING distance < :radius
        ORDER BY distance
    """)

    result = db.execute(query, {
        "lat": lat,
        "lng": lng,
        "radius": radius_km,
        "admin_hospital": admin.hospital_id
    })

    doctors = result.fetchall()

    return {
        "status": True,
        "count": len(doctors),
        "doctors": [
            {
                "id": row._mapping["id"],
                "name": row._mapping["name"],   # ⚠ use correct column
                "email": row._mapping["email"],
                "latitude": row._mapping["latitude"],
                "longitude": row._mapping["longitude"],
                "distance_km": round(row._mapping["distance"], 2),
                "status": row._mapping["status"]
            }
            for row in doctors
        ]
    }


@app.post("/doctor/update-location")
def update_location(
    doctor_id: int,
    lat: float,
    lng: float,
    db: Session = Depends(get_db)
):

    doctor = db.query(User).filter(
        User.id == doctor_id,
        User.role == "doctor"
    ).first()

    if not doctor:
        raise HTTPException(status_code=404, detail="Doctor not found")

    doctor.latitude = lat
    doctor.longitude = lng
    db.commit()

    return {"status": True, "message": "Location updated"}


@app.post("/notifications/send")
def send_notification(sender_id: int, receiver_id: int, message: str, type: str, patient_id: int = None, db: Session = Depends(get_db)):
    notification = Notification(
        sender_id=sender_id,
        receiver_id=receiver_id,
        patient_id=patient_id,
        message=message,
        type=type
    )
    db.add(notification)
    db.commit()
    return {"status": True}

@app.get("/notifications/{user_id}")
def get_notifications(user_id: int, db: Session = Depends(get_db)):

    notifications = db.query(Notification).filter(
        Notification.receiver_id == user_id,
        Notification.status == "UNREAD",
        Notification.type != "CASE_ASSIGNMENT"   # 👈 exclude assignment
    ).order_by(Notification.created_at.desc()).all()

    return [
        {
            "id": n.id,
            "type": n.type,
            "message": n.message,
            "status": n.status,
            "action": n.action,
            "patient_id": n.patient_id,
            "created_at": n.created_at
        }
        for n in notifications
    ]


@app.get("/doctor/pending-assignment/{doctor_id}")
def get_pending_assignment(doctor_id: int, db: Session = Depends(get_db)):

    notification = db.query(Notification).filter(
        Notification.receiver_id == doctor_id,
        Notification.type == "CASE_ASSIGNMENT",
        Notification.status == "UNREAD",
        Notification.action == "PENDING"
    ).order_by(Notification.created_at.desc()).first()

    if not notification:
        # Check if there's ANY notification for this doctor to narrow down filters
        any_notif = db.query(Notification).filter(Notification.receiver_id == doctor_id).first()
        return {
            "assignment": None, 
            "debug": {
                "reason": "No PENDING CASE_ASSIGNMENT unread notification found",
                "has_any_notif": any_notif is not None,
                "queried_doctor_id": doctor_id
            }
        }

    patient = db.query(Patient).filter(
        Patient.id == notification.patient_id,
        Patient.status == "WAITING"  # ✅ IMPORTANT: Only show if patient is still waiting
    ).first()

    if not patient:
        # Check if patient exists at all
        real_patient = db.query(Patient).filter(Patient.id == notification.patient_id).first()
        if real_patient:
             # Patient is not WAITING anymore
             notification.status = "READ"
             notification.action = "EXPIRED"
             db.commit()
             return {
                "assignment": None,
                "debug": {
                    "reason": f"Patient {notification.patient_id} status is {real_patient.status} (expired)",
                    "notification_id": notification.id
                }
            }
        
        return {
            "assignment": None,
            "debug": {
                "reason": f"Patient ID {notification.patient_id} not found in DB",
                "notification_id": notification.id
            }
        }

    return {
        "notification_id": notification.id,
        "created_at": notification.created_at,
        "patient": {
            "id": patient.id,
            "full_name": patient.full_name,
            "age": patient.age,
            "gender": patient.gender,
            "case_type": patient.case_type,
            "bp": f"{patient.systolic}/{patient.diastolic}",
            "spo2": patient.spo2,
            "temperature": patient.temperature,
            "respiratory_rate": patient.respiratory_rate,
            "chief_complaint": patient.chief_complaint
        }
    }



@app.post("/doctor/reject-case")
def reject_case(notification_id: int, doctor_id: int, db: Session = Depends(get_db)):

    notification = db.query(Notification).filter(Notification.id == notification_id).first()

    if not notification:
        raise HTTPException(status_code=404, detail="Notification not found")

    if notification.receiver_id != doctor_id:
        raise HTTPException(status_code=403, detail="Not authorized")

    if notification.action != "PENDING":
        raise HTTPException(status_code=400, detail="Already processed")

    notification.action = "REJECTED"
    notification.status = "READ"

    # ✅ ALSO mark any other pending assignment notifications for THIS doctor and patient as READ/REJECTED
    db.query(Notification).filter(
        Notification.receiver_id == doctor_id,
        Notification.patient_id == notification.patient_id,
        Notification.type == "CASE_ASSIGNMENT",
        Notification.action == "PENDING"
    ).update({
        "status": "READ",
        "action": "REJECTED"
    }, synchronize_session=False)

    db.commit()

    # 🔔 Notify Admin
    rejection_notification = Notification(
        sender_id=doctor_id,
        receiver_id=notification.sender_id,  # admin
        patient_id=notification.patient_id,
        type="REJECTION",
        message="Doctor rejected the case assignment",
        status="UNREAD"
    )

    db.add(rejection_notification)
    db.commit()

    # Push to admin
    admin = db.query(User).filter(User.id == notification.sender_id).first()

    if admin.device_token:
        send_push_notification(
            admin.device_token,
            "Case Rejected",
            "Doctor rejected assignment"
        )

    return {"status": True, "message": "Case rejected"}



@app.post("/doctor/begin-assessment")
def begin_assessment(doctor_id: int, paramedic_id: int, patient_id: int, db: Session = Depends(get_db)):

    paramedic = db.query(User).filter(User.id == paramedic_id).first()

    if not paramedic:
        raise HTTPException(status_code=404, detail="Paramedic not found")

    notification = Notification(
        sender_id=doctor_id,
        receiver_id=paramedic_id,
        patient_id=patient_id,
        type="ASSESSMENT",
        message="Doctor requested vital check",
        status="UNREAD"
    )

    db.add(notification)
    db.commit()

    if paramedic.device_token:
        send_push_notification(
            paramedic.device_token,
            "Assessment Required",
            "Please check patient vitals"
        )

    return {"status": True}

@app.post("/doctor/administer-medication")
def administer_medication(
    doctor_id: int,
    paramedic_id: int,
    patient_id: int,
    notes: str,
    db: Session = Depends(get_db)
):

    # 1️⃣ Save to action history
    timeline_log = PatientActionLog(
        patient_id=patient_id,
        doctor_id=doctor_id,
        action_type="MEDICATION",
        notes=notes
    )
    db.add(timeline_log)

    # 2️⃣ Send notification to paramedic
    notification = Notification(
        sender_id=doctor_id,
        receiver_id=paramedic_id,
        patient_id=patient_id,
        type="MEDICATION",
        message=notes
    )
    db.add(notification)

    db.commit()

    return {"status": True}


FCM_SERVER_KEY = "YOUR_FIREBASE_SERVER_KEY"

def send_push_notification(device_token, title, body):

    url = "https://fcm.googleapis.com/fcm/send"

    headers = {
        "Authorization": f"key={FCM_SERVER_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "to": device_token,
        "notification": {
            "title": title,
            "body": body
        },
        "data": {
            "click_action": "OPEN_ACTIVITY"
        }
    }

    response = requests.post(url, json=payload, headers=headers)
    return response.json()

def delete_old_notifications():
    db = SessionLocal()
    one_week_ago = datetime.utcnow() - timedelta(days=7)

    db.execute(
        text("DELETE FROM notifications WHERE created_at < :date"),
        {"date": one_week_ago}
    )


    db.commit()
    db.close()

    print("Old notifications deleted")


@app.put("/notifications/read/{id}")
def mark_read(id: int, db: Session = Depends(get_db)):

    notification = db.query(Notification).filter(Notification.id == id).first()

    if not notification:
        raise HTTPException(status_code=404, detail="Notification not found")

    notification.status = "READ"
    db.commit()

    return {"status": True}

@app.post("/notifications/action")
def handle_action(notification_id: int, action: str, db: Session = Depends(get_db)):

    notification = db.query(Notification).filter(Notification.id == notification_id).first()

    if action == "ACCEPT":
        notification.status = "ACCEPTED"
        # assign patient here
    elif action == "REJECT":
        notification.status = "REJECTED"

    db.commit()
    return {"status": True}

def expire_pending_notifications():
    db = SessionLocal()

    two_minutes_ago = datetime.utcnow() - timedelta(minutes=2)

    expired = db.query(Notification).filter(
        Notification.type == "CASE_ASSIGNMENT",
        Notification.action == "PENDING",
        Notification.created_at < two_minutes_ago
    ).all()

    for notif in expired:
        notif.action = "EXPIRED"
        notif.status = "READ"

    db.commit()
    db.close()

    print("Expired pending assignments")


# 🔥 START SCHEDULER AFTER FUNCTION DEFINITION
scheduler = BackgroundScheduler()
scheduler.add_job(expire_pending_notifications, "interval", seconds=600)
scheduler.start()


@app.get("/paramedic/my-patients/{paramedic_id}")
def get_my_patients(paramedic_id: int, db: Session = Depends(get_db)):

    user = db.query(User).filter(User.id == paramedic_id).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    if user.role != "paramedic":
        raise HTTPException(status_code=403, detail="Access denied")

    patients = db.query(Patient).filter(
        Patient.paramedic_id == paramedic_id,
        Patient.status == "IN_TREATMENT"
    ).all()

    return patients
@app.post("/admin/add-user")
def admin_add_user(admin_id: int, user: UserCreate, db: Session = Depends(get_db)):

    admin = db.query(User).filter(
        User.id == admin_id,
        User.role == "admin"
    ).first()

    if not admin:
        raise HTTPException(status_code=403, detail="Only admin allowed")

    if user.role.lower() not in ["doctor", "paramedic"]:
        raise HTTPException(status_code=400, detail="Invalid role")

    if db.query(User).filter(User.email == user.email).first():
        raise HTTPException(status_code=400, detail="Email already exists")

    validate_password(user.password)

    new_user = User(
        name=user.name,
        email=user.email,
        role=user.role,
        password=user.password,
        phone=user.phone,
        license_number=user.license_number,
        department=user.department,
        joined_date=user.joined_date,
        hospital_id=admin.hospital_id,
        status="ACTIVE",
        is_approved=True # Changed to True for immediate access as it is added by Admin
    )

    db.add(new_user)
    db.commit()

    return {"status": True, "message": "User created successfully"}



@app.get("/admin/staff/{admin_id}")
def get_staff(admin_id: int, db: Session = Depends(get_db)):

    admin = db.query(User).filter(
        User.id == admin_id,
        User.role == "admin"
    ).first()

    if not admin:
        raise HTTPException(status_code=403, detail="Access denied")

    staff = db.query(User).filter(
        User.hospital_id == admin.hospital_id,
        User.role.in_(["doctor", "paramedic"])
    ).all()

    return [
        {
            "id": user.id,
            "name": user.name,
            "email": user.email,
            "role": user.role,
            "phone": user.phone,
            "address": user.address,
            "department": user.department,
            "profile_photo": user.profile_photo
        }
        for user in staff
    ]



@app.put("/admin/update-user/{admin_id}/{user_id}")
def update_staff(
    admin_id: int,
    user_id: int,
    data: UpdateStaffRequest,
    db: Session = Depends(get_db)
):

    admin = db.query(User).filter(
        User.id == admin_id,
        User.role == "admin"
    ).first()

    if not admin:
        raise HTTPException(status_code=403, detail="Access denied")

    user = db.query(User).filter(
        User.id == user_id,
        User.hospital_id == admin.hospital_id
    ).first()

    if not user:
        raise HTTPException(status_code=403, detail="Cannot edit this user")

    # Prevent editing other admins (optional security)
    if user.role == "admin":
        raise HTTPException(status_code=400, detail="Cannot edit another admin")

    if data.name is not None:
        user.name = data.name
    if data.phone is not None:
        user.phone = data.phone
    if data.address is not None:
        user.address = data.address
    if data.department is not None:
        user.department = data.department

    db.commit()

    return {"status": True, "message": "User updated successfully"}


@app.delete("/admin/delete-user/{admin_id}/{user_id}")
def delete_user(admin_id: int, user_id: int, db: Session = Depends(get_db)):

    admin = db.query(User).filter(
        User.id == admin_id,
        User.role == "admin"
    ).first()

    if not admin:
        raise HTTPException(status_code=403, detail="Access denied")

    user = db.query(User).filter(
        User.id == user_id,
        User.hospital_id == admin.hospital_id
    ).first()

    if not user:
        raise HTTPException(status_code=403, detail="Cannot delete this user")

    # ❌ Cannot delete himself
    if user.id == admin_id:
        raise HTTPException(status_code=400, detail="Cannot delete yourself")

    # ❌ Cannot delete another admin
    if user.role == "admin":
        raise HTTPException(status_code=400, detail="Cannot delete another admin")

    db.delete(user)
    db.commit()

    return {"status": True, "message": "User deleted successfully"}


@app.get("/admin/dashboard-stats/{admin_id}")
def admin_dashboard_stats(admin_id: int, db: Session = Depends(get_db)):

    admin = db.query(User).filter(
        User.id == admin_id,
        User.role == "admin"
    ).first()

    if not admin:
        raise HTTPException(status_code=403, detail="Access denied")

    hospital_id = admin.hospital_id

    # Total Doctors
    total_doctors = db.query(User).filter(
        User.hospital_id == hospital_id,
        User.role == "doctor"
    ).count()

    # Available Doctors (ACTIVE)
    available_doctors = db.query(User).filter(
        User.hospital_id == hospital_id,
        User.role == "doctor",
        User.status == "ACTIVE"
    ).count()

    # Consulting Doctors (BUSY)
    consulting_doctors = db.query(User).filter(
        User.hospital_id == hospital_id,
        User.role == "doctor",
        User.status == "BUSY"
    ).count()

    # Total Paramedics
    total_paramedics = db.query(User).filter(
        User.hospital_id == hospital_id,
        User.role == "paramedic"
    ).count()

    # Active Cases (CRITICAL & WAITING)
    active_cases = db.query(Patient).filter(
        Patient.hospital_id == hospital_id,
        Patient.case_type == "CRITICAL",
        Patient.status == "WAITING"
    ).count()

    return {
        "total_doctors": total_doctors,
        "available_doctors": available_doctors,
        "consulting_doctors": consulting_doctors,
        "total_paramedics": total_paramedics,
        "active_cases": active_cases
    }





@app.get("/doctor/my-patients/{doctor_id}")
def get_doctor_patients(doctor_id: int, db: Session = Depends(get_db)):

    patients = db.query(Patient).filter(
        Patient.assigned_doctor_id == doctor_id,
        Patient.status == "IN_TREATMENT"
    ).all()

    import json

    def safe_json_load(value):
        try:
            return json.loads(value) if value else []
        except:
            return []

    def serialize_patient(p):
        return {
            "id": p.id,
            "full_name": p.full_name,
            "age": p.age,
            "gender": p.gender,
            "phone": p.phone,
            "address": p.address,
            "email": p.email,
            "chief_complaint": p.chief_complaint,
            "systolic": p.systolic,
            "diastolic": p.diastolic,
            "heart_rate": p.heart_rate,
            "temperature": p.temperature,
            "spo2": p.spo2,
            "respiratory_rate": p.respiratory_rate,
            "avpu": p.avpu,
            "symptoms": safe_json_load(p.symptoms),
            "trauma_types": safe_json_load(p.trauma_types),
            "medical_conditions": safe_json_load(p.medical_conditions),
            "medications": safe_json_load(p.medications),
            "allergies": safe_json_load(p.allergies),
            "case_type": p.case_type,
            "ai_risk_score": p.ai_risk_score,
            "status": p.status,
            "doctor_id": p.assigned_doctor_id,
            "paramedic_name": p.paramedic.name if p.paramedic else None,
            "created_at": p.created_at if hasattr(p, 'created_at') else None
        }

    return [serialize_patient(p) for p in patients]


@app.get("/paramedic/waiting-count/{paramedic_id}")
def paramedic_waiting_count(paramedic_id: int, db: Session = Depends(get_db)):

    paramedic = db.query(User).filter(
        User.id == paramedic_id,
        User.role == "paramedic"
    ).first()

    if not paramedic:
        raise HTTPException(status_code=404, detail="Paramedic not found")

    result = db.query(
        Patient.case_type,
        func.count(Patient.id)
    ).filter(
        Patient.status == "WAITING",
        Patient.paramedic_id == paramedic_id
    ).group_by(Patient.case_type).all()

    # Default values
    counts = {
        "CRITICAL": 0,
        "URGENT": 0,
        "NON-URGENT": 0
    }

    for case_type, count in result:
        counts[case_type] = count

    return {
        "status": True,
        "waiting_counts": {
            "critical": counts["CRITICAL"],
            "urgent": counts["URGENT"],
            "non_urgent": counts["NON-URGENT"]
        },
        "total_waiting": sum(counts.values())
    }

@app.get("/patients/{patient_id}/timeline")
def get_patient_timeline(patient_id: int, db: Session = Depends(get_db)):

    logs = db.query(PatientActionLog).filter(
        PatientActionLog.patient_id == patient_id
    ).order_by(PatientActionLog.created_at.asc()).all()

    return [
        {
            "action_type": log.action_type,
            "notes": log.notes,
            "doctor_id": log.doctor_id,
            "timestamp": log.created_at
        }
        for log in logs
    ]

# ================= NOTIFICATION MODULE =================

@app.get("/notifications/{user_id}")
def get_notifications(user_id: int, db: Session = Depends(get_db)):
    notifications = db.query(Notification).filter(
        Notification.receiver_id == user_id,
        Notification.status == "UNREAD",
        Notification.type != "CASE_ASSIGNMENT"
    ).order_by(Notification.created_at.desc()).all()

    return [
        {
            "id": n.id,
            "type": n.type,
            "message": n.message,
            "status": n.status,
            "action": n.action,
            "patient_id": n.patient_id,
            "created_at": n.created_at
        }
        for n in notifications
    ]

@app.put("/notifications/read/{id}")
def mark_read(id: int, db: Session = Depends(get_db)):
    notification = db.query(Notification).filter(Notification.id == id).first()
    if not notification:
        raise HTTPException(status_code=404, detail="Notification not found")
    notification.status = "READ"
    db.commit()
    return {"status": True}

@app.put("/notifications/mark_all_read/{user_id}")
def mark_all_read(user_id: int, db: Session = Depends(get_db)):
    db.query(Notification).filter(
        Notification.receiver_id == user_id,
        Notification.status == "UNREAD",
        Notification.type != "CASE_ASSIGNMENT"
    ).update({"status": "READ"})
    db.commit()
    return {"status": True}
