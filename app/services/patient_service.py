from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from fastapi import HTTPException, status

from app.logger import logger
from app.models.patient_models import Patient
from app.shemas.patient_schema import (
    PatientCreate,
    PatientUpdate,
)


def create_patient_profile(
    db: Session,
    user_id: int,
    patient_data: PatientCreate,
):
    """
    Create a patient profile.
    """

    existing_patient = (
        db.query(Patient)
        .filter(Patient.user_id == user_id)
        .first()
    )

    if existing_patient:
        logger.warning(f"Patient profile already exists for user {user_id}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Patient profile already exists."
        )

    try:
        patient = Patient(
            user_id=user_id,
            gender=patient_data.gender,
            date_of_birth=patient_data.date_of_birth,
            blood_group=patient_data.blood_group,
            phone=patient_data.phone,
            address=patient_data.address,
            emergency_contact=patient_data.emergency_contact,
        )

        db.add(patient)
        db.commit()
        db.refresh(patient)

        logger.info(f"Patient profile created for user {user_id}")

        return patient

    except SQLAlchemyError:
        db.rollback()
        logger.exception("Failed to create patient profile")

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unable to create patient profile."
        )

def get_patient_profile(
    db: Session,
    user_id: int,
):
    """
    Get patient profile.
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
            detail="Patient profile not found."
        )

    return patient


def update_patient_profile(
    db: Session,
    user_id: int,
    patient_data: PatientUpdate,
):
    """
    Update patient profile.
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
            detail="Patient profile not found."
        )

    update_data = patient_data.model_dump(exclude_unset=True)

    try:
        for key, value in update_data.items():
            setattr(patient, key, value)

        db.commit()
        db.refresh(patient)

        logger.info(f"Patient profile updated for user {user_id}")

        return patient

    except SQLAlchemyError:
        db.rollback()
        logger.exception("Failed to update patient profile")

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unable to update patient profile."
        )

