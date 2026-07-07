from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies.auth_dependencies import get_current_user

from app.models.uer_models import User

from app.shemas.appointment_schema import (
    AppointmentCreate,
    AppointmentResponse,
)

from app.services.appointment_service import (
    create_appointment,
    get_patient_appointments,
    get_doctor_appointments,
    get_appointment_by_id,
    accept_appointment,
    reject_appointment,
    cancel_appointment,
    complete_appointment,
    reschedule_appointment,
)

router = APIRouter()


@router.post(
    "/",
    response_model=AppointmentResponse,
)
def book_appointment(
    appointment_data: AppointmentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return create_appointment(
        db,
        current_user.id,
        appointment_data,
    )


@router.get(
    "/patient",
    response_model=list[AppointmentResponse],
)
def patient_appointments(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return get_patient_appointments(
        db,
        current_user.id,
    )


@router.get(
    "/doctor",
    response_model=list[AppointmentResponse],
)
def doctor_appointments(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return get_doctor_appointments(
        db,
        current_user.id,
    )

@router.get(
    "/{appointment_id}",
    response_model=AppointmentResponse,
)
def appointment_details(
    appointment_id: int,
    db: Session = Depends(get_db),
):
    return get_appointment_by_id(
        db,
        appointment_id,
    )

@router.put(
    "/{appointment_id}/accept",
    response_model=AppointmentResponse,
)
def accept(
    appointment_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return accept_appointment(
        db,
        appointment_id,
        current_user.id,
    )

@router.put(
    "/{appointment_id}/reject",
    response_model=AppointmentResponse,
)
def reject(
    appointment_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return reject_appointment(
        db,
        appointment_id,
        current_user.id,
    )

@router.put(
    "/{appointment_id}/cancel",
    response_model=AppointmentResponse,
)
def cancel(
    appointment_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return cancel_appointment(
        db,
        appointment_id,
        current_user.id,
    )

@router.put(
    "/{appointment_id}/complete",
    response_model=AppointmentResponse,
)
def complete(
    appointment_id: int,
    doctor_notes: str = "",
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return complete_appointment(
        db,
        appointment_id,
        current_user.id,
        doctor_notes,
    )

@router.put(
    "/{appointment_id}/reschedule",
    response_model=AppointmentResponse,
)
def reschedule(
    appointment_id: int,
    appointment_data: AppointmentCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return reschedule_appointment(
        db,
        appointment_id,
        current_user.id,
        appointment_data,
    )

