from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies.auth_dependencies import get_current_user

from app.models.uer_models import User

from app.shemas.doctor_availability_schema import (
    DoctorAvailabilityCreate,
    DoctorAvailabilityUpdate,
    DoctorAvailabilityResponse,
)

from app.services.doctor_availability_service import (
    create_availability,
    get_doctor_availability,
    update_availability,
    delete_availability,
)

router = APIRouter()


@router.post(
    "/",
    response_model=DoctorAvailabilityResponse,
)
def create_slot(
    availability_data: DoctorAvailabilityCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return create_availability(
        db,
        current_user.id,
        availability_data,
    )

@router.get(
    "/",
    response_model=list[DoctorAvailabilityResponse],
)
def get_slots(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return get_doctor_availability(
        db,
        current_user.id,
    )


@router.put(
    "/{availability_id}",
    response_model=DoctorAvailabilityResponse,
)
def update_slot(
    availability_id: int,
    availability_data: DoctorAvailabilityUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return update_availability(
        db,
        availability_id,
        current_user.id,
        availability_data,
    )



@router.delete(
    "/{availability_id}",
)
def delete_slot(
    availability_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return delete_availability(
        db,
        availability_id,
        current_user.id,
    )