from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from fastapi import HTTPException, status

from app.logger import logger
from app.models.doctor_models import Doctor
from app.models.doctor_availability_models import DoctorAvailability
from app.shemas.doctor_availability_schema import (
    DoctorAvailabilityCreate,
    DoctorAvailabilityUpdate,
)


def create_availability(
    db: Session,
    user_id: int,
    availability_data: DoctorAvailabilityCreate,
):
    """
    Create a doctor's availability slot.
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
            detail="Doctor profile not found."
        )

    try:
        availability = DoctorAvailability(
            doctor_id=doctor.id,
            day_of_week=availability_data.day_of_week,
            start_time=availability_data.start_time,
            end_time=availability_data.end_time,
            is_available=availability_data.is_available,
        )

        db.add(availability)
        db.commit()
        db.refresh(availability)

        logger.info(f"Availability created for doctor {doctor.id}")

        return availability

    except SQLAlchemyError:
        db.rollback()

        logger.exception("Failed to create doctor availability")

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unable to create availability."
        )
    

def get_doctor_availability(
    db: Session,
    user_id: int,
):
    """
    Get all availability slots of the logged-in doctor.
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
            detail="Doctor profile not found."
        )

    return (
        db.query(DoctorAvailability)
        .filter(DoctorAvailability.doctor_id == doctor.id)
        .all()
    )


def update_availability(
    db: Session,
    availability_id: int,
    user_id: int,
    availability_data: DoctorAvailabilityUpdate,
):
    """
    Update an availability slot.
    """

    doctor = (
        db.query(Doctor)
        .filter(Doctor.user_id == user_id)
        .first()
    )

    if not doctor:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Doctor profile not found."
        )

    availability = (
        db.query(DoctorAvailability)
        .filter(
            DoctorAvailability.id == availability_id,
            DoctorAvailability.doctor_id == doctor.id,
        )
        .first()
    )

    if not availability:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Availability not found."
        )

    update_data = availability_data.model_dump(exclude_unset=True)

    try:
        for key, value in update_data.items():
            setattr(availability, key, value)

        db.commit()
        db.refresh(availability)

        logger.info(f"Availability updated: {availability.id}")

        return availability

    except SQLAlchemyError:
        db.rollback()

        logger.exception("Failed to update availability")

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unable to update availability."
        )
    

def delete_availability(
    db: Session,
    availability_id: int,
    user_id: int,
):
    """
    Delete an availability slot.
    """

    doctor = (
        db.query(Doctor)
        .filter(Doctor.user_id == user_id)
        .first()
    )

    if not doctor:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Doctor profile not found."
        )

    availability = (
        db.query(DoctorAvailability)
        .filter(
            DoctorAvailability.id == availability_id,
            DoctorAvailability.doctor_id == doctor.id,
        )
        .first()
    )

    if not availability:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Availability not found."
        )

    try:
        db.delete(availability)
        db.commit()

        logger.info(f"Availability deleted: {availability.id}")

        return {
            "message": "Availability deleted successfully."
        }

    except SQLAlchemyError:
        db.rollback()

        logger.exception("Failed to delete availability")

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unable to delete availability."
        )

def get_available_slots(
    db: Session,
    doctor_id: int,
    day_of_week: str,
):
    """
    Get available slots for a doctor on a specific day.
    """

    return (
        db.query(DoctorAvailability)
        .filter(
            DoctorAvailability.doctor_id == doctor_id,
            DoctorAvailability.day_of_week == day_of_week,
            DoctorAvailability.is_available.is_(True),
        )
        .all()
    )