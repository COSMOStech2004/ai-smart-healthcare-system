from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from fastapi import HTTPException, status

from app.logger import logger
from app.models.doctor_models import Doctor
from app.shemas.doctor_schema import (
    DoctorCreate,
    DoctorUpdate,
)


def create_doctor_profile(
    db: Session,
    user_id: int,
    doctor_data: DoctorCreate,
):
    """
    Create a doctor profile.
    """

    existing_doctor = (
        db.query(Doctor)
        .filter(Doctor.user_id == user_id)
        .first()
    )

    if existing_doctor:
        logger.warning(f"Doctor profile already exists for user {user_id}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Doctor profile already exists."
        )

    try:
        doctor = Doctor(
            user_id=user_id,
            specialization=doctor_data.specialization,
            qualification=doctor_data.qualification,
            experience_years=doctor_data.experience_years,
            consultation_fee=doctor_data.consultation_fee,
            hospital_name=doctor_data.hospital_name,
            license_number=doctor_data.license_number,
            phone=doctor_data.phone,
            bio=doctor_data.bio,
        )

        db.add(doctor)
        db.commit()
        db.refresh(doctor)

        logger.info(f"Doctor profile created for user {user_id}")

        return doctor

    except SQLAlchemyError:
        db.rollback()
        logger.exception("Failed to create doctor profile")

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unable to create doctor profile."
        )
    

def get_doctor_profile(
    db: Session,
    user_id: int,
):
    """
    Get doctor's own profile.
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

    return doctor


def update_doctor_profile(
    db: Session,
    user_id: int,
    doctor_data: DoctorUpdate,
):
    """
    Update doctor profile.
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

    update_data = doctor_data.model_dump(exclude_unset=True)

    try:
        for key, value in update_data.items():
            setattr(doctor, key, value)

        db.commit()
        db.refresh(doctor)

        logger.info(f"Doctor profile updated for user {user_id}")

        return doctor

    except SQLAlchemyError:
        db.rollback()
        logger.exception("Failed to update doctor profile")

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unable to update doctor profile."
        )
    

def get_all_doctors(db: Session):
    """
    Get all doctors.
    """

    doctors = db.query(Doctor).all()

    logger.info("Fetched all doctor profiles")

    return doctors

def get_doctor_by_id(
    db: Session,
    doctor_id: int,
):
    """
    Get doctor by ID.
    """

    doctor = (
        db.query(Doctor)
        .filter(Doctor.id == doctor_id)
        .first()
    )

    if not doctor:
        logger.warning(f"Doctor not found with ID {doctor_id}")
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Doctor not found."
        )

    return doctor