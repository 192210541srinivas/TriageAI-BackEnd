from sqlalchemy import Column, Integer, String, Float, DateTime, Text, Boolean, ForeignKey, Index
from sqlalchemy.sql import func
from database import Base
from datetime import datetime
from sqlalchemy.orm import relationship
from sqlalchemy import Text


from sqlalchemy import ForeignKey

from sqlalchemy import Column, Integer, String, Float, DateTime, Text, Boolean
from sqlalchemy.sql import func
from database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String)
    email = Column(String, unique=True, index=True)
    role = Column(String, index=True)  # admin, doctor, paramedic

    password = Column(String)

    phone = Column(String, nullable=True)
    address = Column(String, nullable=True)
    license_number = Column(String, nullable=True)
    department = Column(String, nullable=True)

    joined_date = Column(DateTime, default=datetime.utcnow)
    profile_photo = Column(String, nullable=True)

    hospital_id = Column(Integer, ForeignKey("hospitals.id"), nullable=False, index=True)

    # Doctor-specific fields (only used if role == doctor)
    status = Column(String, default="ACTIVE", index=True)   # ACTIVE / BUSY
    is_approved = Column(Boolean, default=False)

    # Location (only used for external doctors)
    latitude = Column(Float, nullable=True)
    longitude = Column(Float, nullable=True)
    device_token = Column(String(255), nullable=True)
    

class PatientVitals(Base):
    __tablename__ = "patient_vitals"

    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, nullable=False)

    systolic = Column(Integer)
    diastolic = Column(Integer)
    heart_rate = Column(Integer)
    temperature = Column(Float)
    spo2 = Column(Integer)
    respiratory_rate = Column(Integer)

    recorded_at = Column(DateTime(timezone=True), server_default=func.now())


class DoctorPatientHistory(Base):
    __tablename__ = "doctor_patient_history"

    id = Column(Integer, primary_key=True, index=True)
    doctor_id = Column(Integer, nullable=False)
    patient_id = Column(Integer, nullable=False)

    case_code = Column(String(20), nullable=False)
    case_type = Column(String(20), nullable=False)
    ai_risk_score = Column(Integer, nullable=False)
    outcome = Column(String(50), nullable=False)

    created_at = Column(DateTime(timezone=True), server_default=func.now())


    

class Hospital(Base):
    __tablename__ = "hospitals"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(150), nullable=False)
    location = Column(String(255))
    created_at = Column(DateTime, server_default=func.now())


class Notification(Base):
    __tablename__ = "notifications"

    id = Column(Integer, primary_key=True, index=True)

    sender_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    receiver_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    patient_id = Column(Integer, ForeignKey("patients.id"), nullable=True)

    type = Column(String(50), nullable=False)  # CASE_ASSIGNMENT, REJECTION, ASSESSMENT etc
    message = Column(String(500), nullable=False)

    status = Column(String(20), default="UNREAD")  # UNREAD, READ
    action = Column(String(20), default="PENDING")  # PENDING, ACCEPTED, REJECTED, EXPIRED

    created_at = Column(DateTime(timezone=True), server_default=func.now())


class Patient(Base):
    __tablename__ = "patients"

    id = Column(Integer, primary_key=True, index=True)

    full_name = Column(String(255))
    age = Column(Integer)
    gender = Column(String(50))
    phone = Column(String(50))
    address = Column(Text)
    email = Column(String(255))

    chief_complaint = Column(Text, nullable=True)

    systolic = Column(Integer)
    diastolic = Column(Integer)
    heart_rate = Column(Integer)
    temperature = Column(Float)
    spo2 = Column(Integer)
    respiratory_rate = Column(Integer)

    avpu = Column(String(50))

    symptoms = Column(Text, nullable=True)
    trauma_types = Column(Text, nullable=True)
    medical_conditions = Column(Text, nullable=True)
    medications = Column(Text, nullable=True)
    allergies = Column(Text, nullable=True)

    case_type = Column(String(50))
    ai_risk_score = Column(Float)

    hospital_id = Column(Integer, index=True)

    paramedic_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    assigned_doctor_id = Column(Integer, ForeignKey("users.id"), nullable=True)

    status = Column(String, default="WAITING", index=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # 🔥 ADD THESE TWO RELATIONSHIPS
    paramedic = relationship(
        "User",
        foreign_keys=[paramedic_id]
    )

    assigned_doctor = relationship(
        "User",
        foreign_keys=[assigned_doctor_id]
    )

    __table_args__ = (
        Index("idx_patient_hospital_status", "hospital_id", "status"),
    )


class PatientActionLog(Base):
    __tablename__ = "patient_action_logs"

    id = Column(Integer, primary_key=True, index=True)

    patient_id = Column(Integer, ForeignKey("patients.id"), nullable=False)
    doctor_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    action_type = Column(String(50), nullable=False)  
    # ASSESSMENT, MEDICATION, TEST, DISCHARGE

    notes = Column(Text, nullable=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now())