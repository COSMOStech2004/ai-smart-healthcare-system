from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies.auth_dependencies import get_current_user

from app.models.uer_models import User

from app.shemas.doctor_schema import (
    DoctorCreate,
    DoctorUpdate,
    DoctorResponse,
)

from app.services.doctor_service import (
    create_doctor_profile,
    get_doctor_profile,
    update_doctor_profile,
    get_all_doctors,
    get_doctor_by_id,
)

router = APIRouter()


@router.post(
    "/profile",
    response_model=DoctorResponse,
)
def create_profile(
    doctor_data: DoctorCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return create_doctor_profile(
        db,
        current_user.id,
        doctor_data,
    )


@router.get(
    "/profile",
    response_model=DoctorResponse,
)
def get_profile(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return get_doctor_profile(
        db,
        current_user.id,
    )


@router.put(
    "/profile",
    response_model=DoctorResponse,
)
def update_profile(
    doctor_data: DoctorUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return update_doctor_profile(
        db,
        current_user.id,
        doctor_data,
    )


@router.get(
    "/",
    response_model=list[DoctorResponse],
)
def get_doctors(
    db: Session = Depends(get_db),
):
    return get_all_doctors(db)



@router.get(
    "/{doctor_id}",
    response_model=DoctorResponse,
)
def get_doctor(
    doctor_id: int,
    db: Session = Depends(get_db),
):
    return get_doctor_by_id(
        db,
        doctor_id,
    )

