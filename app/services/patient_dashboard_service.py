from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.models.patient_models import Patient
from app.models.appointment_models import Appointment
from app.models.doctor_models import Doctor
from app.models.uer_models import User

from app.enums.appointment_status import AppointmentStatus

from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.uer_models import User
from app.models.patient_models import Patient
from app.models.appointment_models import Appointment
from app.enums.appointment_status import AppointmentStatus




def get_patient_dashboard(
    db: Session,
    current_user: User
):
    patient = (
        db.query(Patient)
        .filter(
            Patient.user_id == current_user.id
        )
        .first()
    )

    if patient is None:
        raise HTTPException(
            status_code=404,
            detail="Patient profile not found"
        )

  

    upcoming = (
        db.query(Appointment)
        .filter(
            Appointment.patient_id == patient.id,
            Appointment.status.in_(
                [
                    AppointmentStatus.PENDING,
                    AppointmentStatus.ACCEPTED,
                ]
            ),
        )
        .count()
    )

    completed = (
        db.query(Appointment)
        .filter(
            Appointment.patient_id == patient.id,
            Appointment.status == AppointmentStatus.COMPLETED,
        )
        .count()
    )

    cancelled = (
        db.query(Appointment)
        .filter(
            Appointment.patient_id == patient.id,
            Appointment.status == AppointmentStatus.CANCELLED,
        )
        .count()
    )

 
    recent_appointments = (
        db.query(Appointment)
        .filter(
            Appointment.patient_id == patient.id
        )
        .order_by(
            Appointment.appointment_date.desc(),
            Appointment.appointment_time.desc(),
        )
        .limit(5)
        .all()
    )

    recent_data = []

    for appointment in recent_appointments:

        doctor_name = appointment.doctor.user.name

        recent_data.append(
            {
                "doctor_name": doctor_name,
                "appointment_date": appointment.appointment_date,
                "appointment_time": appointment.appointment_time,
                "status": appointment.status.value,
            }
        )



    return {
        "patient_name": current_user.name,
        "upcoming": upcoming,
        "completed": completed,
        "cancelled": cancelled,
        "recent_appointments": recent_data,
    }