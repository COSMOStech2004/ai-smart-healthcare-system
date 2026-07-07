from datetime import date, time
from typing import Optional

from pydantic import BaseModel, ConfigDict

from app.enums import AppointmentStatus


class AppointmentBase(BaseModel):
    doctor_id: int
    appointment_date: date
    appointment_time: time
    reason: Optional[str] = None


class AppointmentCreate(AppointmentBase):
    pass


class AppointmentUpdate(BaseModel):
    status: Optional[AppointmentStatus] = None
    reason: Optional[str] = None
    doctor_notes: Optional[str] = None


class AppointmentResponse(BaseModel):
    id: int
    patient_id: int
    doctor_id: int
    appointment_date: date
    appointment_time: time
    status: AppointmentStatus
    reason: Optional[str] = None
    doctor_notes: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)