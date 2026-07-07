from datetime import date, time
from pydantic import BaseModel

class RecentAppointment(BaseModel):
    doctor_name: str
    appointment_date: date
    appointment_time: time
    status: str

    class Config:
        from_attributes = True


class PatientDashboardResponse(BaseModel):
    patient_name: str
    upcoming: int
    completed: int
    cancelled: int
    recent_appointments: list[RecentAppointment]