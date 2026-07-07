from datetime import date
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from fastapi import HTTPException, status

from app.logger import logger

from app.enums import AppointmentStatus

from app.models.patient_models import Patient
from app.models.doctor_models import Doctor
from app.models.appointment_models import Appointment
from app.models.doctor_availability_models import DoctorAvailability

from app.shemas.appointment_schema import (
    AppointmentCreate,
)


def create_appointment(
    db: Session,
    user_id: int,
    appointment_data: AppointmentCreate,
):
    """
    Book a new appointment.
    """

    patient = (
        db.query(Patient)
        .filter(Patient.user_id == user_id)
        .first()
    )

    if not patient:
        logger.warning(f"Patient profile not found for user {user_id}")

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Patient profile not found.",
        )

    doctor = (
        db.query(Doctor)
        .filter(Doctor.id == appointment_data.doctor_id)
        .first()
    )

    if not doctor:
        logger.warning(
            f"Doctor not found: {appointment_data.doctor_id}"
        )

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Doctor not found.",
        )

    if appointment_data.appointment_date < date.today():

        logger.warning("Appointment attempted in the past.")

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cannot book appointment in the past.",
        )

    day_name = appointment_data.appointment_date.strftime("%A")

    availability = (
        db.query(DoctorAvailability)
        .filter(
            DoctorAvailability.doctor_id == doctor.id,
            DoctorAvailability.day_of_week == day_name,
            DoctorAvailability.start_time
            <= appointment_data.appointment_time,
            DoctorAvailability.end_time
            >= appointment_data.appointment_time,
            DoctorAvailability.is_available.is_(True),
        )
        .first()
    )

    if not availability:

        logger.warning(
            f"Doctor {doctor.id} unavailable on {day_name}"
        )

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Doctor is unavailable for this time.",
        )

    existing = (
        db.query(Appointment)
        .filter(
            Appointment.doctor_id == doctor.id,
            Appointment.appointment_date
            == appointment_data.appointment_date,
            Appointment.appointment_time
            == appointment_data.appointment_time,
            Appointment.status != AppointmentStatus.CANCELLED,
        )
        .first()
    )

    if existing:

        logger.warning(
            "Appointment slot already booked."
        )

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Appointment slot already booked.",
        )

    try:

        appointment = Appointment(
            patient_id=patient.id,
            doctor_id=doctor.id,
            appointment_date=appointment_data.appointment_date,
            appointment_time=appointment_data.appointment_time,
            status=AppointmentStatus.PENDING,
            reason=appointment_data.reason,
        )

        db.add(appointment)

        db.commit()

        db.refresh(appointment)

        logger.info(
            f"Appointment created successfully. ID={appointment.id}"
        )

        return appointment

    except SQLAlchemyError:

        db.rollback()

        logger.exception(
            "Database error while creating appointment."
        )

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unable to create appointment.",
        )
    


def get_patient_appointments(
    db: Session,
    user_id: int,
):
    """
    Get all appointments of the logged-in patient.
    """

    patient = (
        db.query(Patient)
        .filter(Patient.user_id == user_id)
        .first()
    )

    if not patient:

        logger.warning(
            f"Patient not found for user {user_id}"
        )

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Patient profile not found.",
        )

    appointments = (
        db.query(Appointment)
        .filter(Appointment.patient_id == patient.id)
        .order_by(
            Appointment.appointment_date.desc(),
            Appointment.appointment_time.desc(),
        )
        .all()
    )

    logger.info(
        f"Fetched appointments for patient {patient.id}"
    )

    return appointments


def get_doctor_appointments(
    db: Session,
    user_id: int,
):
    """
    Get all appointments of the logged-in doctor.
    """

    doctor = (
        db.query(Doctor)
        .filter(Doctor.user_id == user_id)
        .first()
    )

    if not doctor:

        logger.warning(
            f"Doctor not found for user {user_id}"
        )

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Doctor profile not found.",
        )

    appointments = (
        db.query(Appointment)
        .filter(Appointment.doctor_id == doctor.id)
        .order_by(
            Appointment.appointment_date.desc(),
            Appointment.appointment_time.desc(),
        )
        .all()
    )

    logger.info(
        f"Fetched appointments for doctor {doctor.id}"
    )

    return appointments



def get_appointment_by_id(
    db: Session,
    appointment_id: int,
):
    """
    Get appointment details by appointment ID.
    """

    appointment = (
        db.query(Appointment)
        .filter(Appointment.id == appointment_id)
        .first()
    )

    if not appointment:

        logger.warning(
            f"Appointment not found: {appointment_id}"
        )

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Appointment not found.",
        )

    return appointment


def accept_appointment(
    db: Session,
    appointment_id: int,
    user_id: int,
):
    """
    Accept an appointment.
    """

    doctor = (
        db.query(Doctor)
        .filter(Doctor.user_id == user_id)
        .first()
    )

    if not doctor:
        logger.warning(f"Doctor profile not found for user {user_id}")

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Doctor profile not found.",
        )

    appointment = (
        db.query(Appointment)
        .filter(
            Appointment.id == appointment_id,
            Appointment.doctor_id == doctor.id,
        )
        .first()
    )

    if not appointment:
        logger.warning(f"Appointment {appointment_id} not found.")

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Appointment not found.",
        )

    if appointment.status != AppointmentStatus.PENDING:

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only pending appointments can be accepted.",
        )

    try:

        appointment.status = AppointmentStatus.ACCEPTED

        db.commit()
        db.refresh(appointment)

        logger.info(
            f"Appointment {appointment.id} accepted."
        )

        return appointment

    except SQLAlchemyError:

        db.rollback()

        logger.exception(
            "Failed to accept appointment."
        )

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unable to accept appointment.",
        )
    
def reject_appointment(
    db: Session,
    appointment_id: int,
    user_id: int,
):
    """
    Reject an appointment.
    """

    doctor = (
        db.query(Doctor)
        .filter(Doctor.user_id == user_id)
        .first()
    )

    if not doctor:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Doctor profile not found.",
        )

    appointment = (
        db.query(Appointment)
        .filter(
            Appointment.id == appointment_id,
            Appointment.doctor_id == doctor.id,
        )
        .first()
    )

    if not appointment:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Appointment not found.",
        )

    if appointment.status != AppointmentStatus.PENDING:

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only pending appointments can be rejected.",
        )

    try:

        appointment.status = AppointmentStatus.REJECTED

        db.commit()
        db.refresh(appointment)

        logger.info(
            f"Appointment {appointment.id} rejected."
        )

        return appointment

    except SQLAlchemyError:

        db.rollback()

        logger.exception(
            "Failed to reject appointment."
        )

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unable to reject appointment.",
        )
    
def cancel_appointment(
    db: Session,
    appointment_id: int,
    user_id: int,
):
    """
    Cancel an appointment.
    Only the patient who booked it can cancel it.
    """

    patient = (
        db.query(Patient)
        .filter(Patient.user_id == user_id)
        .first()
    )

    if not patient:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Patient profile not found.",
        )

    appointment = (
        db.query(Appointment)
        .filter(
            Appointment.id == appointment_id,
            Appointment.patient_id == patient.id,
        )
        .first()
    )

    if not appointment:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Appointment not found.",
        )

    if appointment.status in [
        AppointmentStatus.CANCELLED,
        AppointmentStatus.COMPLETED,
    ]:

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Appointment cannot be cancelled.",
        )

    try:

        appointment.status = AppointmentStatus.CANCELLED

        db.commit()
        db.refresh(appointment)

        logger.info(
            f"Appointment {appointment.id} cancelled."
        )

        return appointment

    except SQLAlchemyError:

        db.rollback()

        logger.exception(
            "Failed to cancel appointment."
        )

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unable to cancel appointment.",
        )

def complete_appointment(
    db: Session,
    appointment_id: int,
    user_id: int,
    doctor_notes: str = None,
):
    """
    Mark an appointment as completed.
    Only the assigned doctor can complete the appointment.
    """

    doctor = (
        db.query(Doctor)
        .filter(Doctor.user_id == user_id)
        .first()
    )

    if not doctor:
        logger.warning(f"Doctor profile not found for user {user_id}")

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Doctor profile not found.",
        )

    appointment = (
        db.query(Appointment)
        .filter(
            Appointment.id == appointment_id,
            Appointment.doctor_id == doctor.id,
        )
        .first()
    )

    if not appointment:
        logger.warning(f"Appointment {appointment_id} not found.")

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Appointment not found.",
        )

    if appointment.status != AppointmentStatus.ACCEPTED:

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only accepted appointments can be completed.",
        )

    try:

        appointment.status = AppointmentStatus.COMPLETED

        if doctor_notes:
            appointment.doctor_notes = doctor_notes

        db.commit()
        db.refresh(appointment)

        logger.info(
            f"Appointment {appointment.id} completed."
        )

        return appointment

    except SQLAlchemyError:

        db.rollback()

        logger.exception(
            "Failed to complete appointment."
        )

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unable to complete appointment.",
        )
    
def reschedule_appointment(
    db: Session,
    appointment_id: int,
    user_id: int,
    appointment_data: AppointmentCreate,
):
    """
    Reschedule an existing appointment.
    Only the patient who booked the appointment can reschedule it.
    """

    patient = (
        db.query(Patient)
        .filter(Patient.user_id == user_id)
        .first()
    )

    if not patient:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Patient profile not found.",
        )

    appointment = (
        db.query(Appointment)
        .filter(
            Appointment.id == appointment_id,
            Appointment.patient_id == patient.id,
        )
        .first()
    )

    if not appointment:

        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Appointment not found.",
        )

    if appointment.status in [
        AppointmentStatus.CANCELLED,
        AppointmentStatus.COMPLETED,
    ]:

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="This appointment cannot be rescheduled.",
        )

    if appointment_data.appointment_date < date.today():

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Cannot reschedule to a past date.",
        )

    doctor = (
        db.query(Doctor)
        .filter(Doctor.id == appointment.doctor_id)
        .first()
    )

    day_name = appointment_data.appointment_date.strftime("%A")

    availability = (
        db.query(DoctorAvailability)
        .filter(
            DoctorAvailability.doctor_id == doctor.id,
            DoctorAvailability.day_of_week == day_name,
            DoctorAvailability.start_time <= appointment_data.appointment_time,
            DoctorAvailability.end_time >= appointment_data.appointment_time,
            DoctorAvailability.is_available.is_(True),
        )
        .first()
    )

    if not availability:

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Doctor is unavailable for the selected time.",
        )

    existing = (
        db.query(Appointment)
        .filter(
            Appointment.id != appointment.id,
            Appointment.doctor_id == doctor.id,
            Appointment.appointment_date == appointment_data.appointment_date,
            Appointment.appointment_time == appointment_data.appointment_time,
            Appointment.status != AppointmentStatus.CANCELLED,
        )
        .first()
    )

    if existing:

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Selected appointment slot is already booked.",
        )

    try:

        appointment.appointment_date = appointment_data.appointment_date
        appointment.appointment_time = appointment_data.appointment_time
        appointment.reason = appointment_data.reason
        appointment.status = AppointmentStatus.PENDING

        db.commit()
        db.refresh(appointment)

        logger.info(
            f"Appointment {appointment.id} rescheduled."
        )

        return appointment

    except SQLAlchemyError:

        db.rollback()

        logger.exception(
            "Failed to reschedule appointment."
        )

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unable to reschedule appointment.",
        )
    
