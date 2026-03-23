from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

from typing import List



class UserCreate(BaseModel):
    name: str
    email: str
    role: str
    password: str
    phone: str
    license_number: Optional[str] = None
    department: Optional[str] = None
    joined_date: Optional[datetime] = None
    hospital_id: Optional[int] = None   # ✅ make optional

class LoginRequest(BaseModel):
    email: EmailStr
    password: str
    role: Optional[str] = None


class PatientCreate(BaseModel):
    full_name: str
    age: int
    gender: str
    phone: str
    address: str
    email: str

    chief_complaint: Optional[str] = None   # 🔥 ADD THIS

    systolic: int
    diastolic: int
    heart_rate: int
    temperature: float
    spo2: int
    respiratory_rate: int

    avpu: str

    symptoms: Optional[List[str]] = None
    trauma_types: Optional[List[str]] = None
    medical_conditions: Optional[List[str]] = None
    medications: Optional[List[str]] = []
    allergies: Optional[List[str]] = []
    

class PatientClassifyRequest(BaseModel):
    age: int
    systolic: int
    diastolic: int
    heart_rate: int
    temperature: float
    spo2: int
    respiratory_rate: int
    avpu: str
    symptoms: Optional[List[str]] = None
    trauma_types: Optional[List[str]] = None
    medical_conditions: Optional[List[str]] = None
    email: Optional[EmailStr] = None

class VitalsCreate(BaseModel):
    patient_id: int
    systolic: int
    diastolic: int
    heart_rate: int
    temperature: float
    spo2: int
    respiratory_rate: int


# ✅ Forgot password request (send existing password)
class ForgotPasswordEmailRequest(BaseModel):
    email: EmailStr


class UserProfile(BaseModel):
    id: int
    name: str
    email: EmailStr
    role: str
    phone: Optional[str]
    license_number: Optional[str]
    department: Optional[str]
    joined_date: Optional[datetime]
    profile_photo: Optional[str]

    class Config:
        from_attributes = True

# ---------------- UPDATE PROFILE ----------------
class UpdateProfileRequest(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    address: Optional[str] = None

# ---------------- CHANGE PASSWORD ----------------
class ChangePasswordRequest(BaseModel):
    old_password: str
    new_password: str
    confirm_password: str   # re-enter new password



class PatientPriority(BaseModel):
    id: int
    full_name: str
    case_type: str
    ai_risk_score: int

class PriorityDashboardResponse(BaseModel):
    critical: List[PatientPriority]
    urgent: List[PatientPriority]
    non_urgent: List[PatientPriority]

class NotificationCreate(BaseModel):
    sender_id: int
    receiver_id: int
    patient_id: Optional[int] = None
    type: str
    message: str

class NotificationCreate(BaseModel):
    sender_id: int
    receiver_id: int
    patient_id: Optional[int] = None
    type: str
    message: str

class NotificationResponse(BaseModel):
    id: int
    sender_id: int
    receiver_id: int
    patient_id: Optional[int]
    type: str
    message: str
    status: str
    action: str
    created_at: datetime

    class Config:
        from_attributes = True  # For SQLAlchemy ORM


class PatientResponse(BaseModel):
    id: int
    name: str
    age: int | None = None
    gender: str | None = None
    condition: str | None = None
    case_type: str
    risk_score: int | None = None

    class Config:
        from_attributes = True


class UpdateStaffRequest(BaseModel):
    name: Optional[str] = None
    phone: Optional[str] = None
    address: Optional[str] = None
    department: Optional[str] = None