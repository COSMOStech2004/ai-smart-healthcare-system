from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies.auth_dependencies import get_current_user

from app.models.uer_models import User

from app.shemas.patient_schema import (
    PatientCreate,
    PatientUpdate,
    PatientResponse,
)

from app.services.patient_service import (
    create_patient_profile,
    get_patient_profile,
    update_patient_profile,
)

from app.shemas.dashboard_schema import PatientDashboardResponse
from app.services.patient_dashboard_service import get_patient_dashboard
router = APIRouter()


@router.post(
    "/profile",
    response_model=PatientResponse,
)
def create_profile(
    patient_data: PatientCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return create_patient_profile(
        db,
        current_user.id,
        patient_data,
    )


@router.get(
    "/profile",
    response_model=PatientResponse,
)
def get_profile(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return get_patient_profile(
        db,
        current_user.id,
    )


@router.put(
    "/profile",
    response_model=PatientResponse,
)
def update_profile(
    patient_data: PatientUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return update_patient_profile(
        db,
        current_user.id,
        patient_data,
    )


@router.get(
    "/dashboard",
    response_model=PatientDashboardResponse,
)
def patient_dashboard(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return get_patient_dashboard(
        db,
        current_user,
    )