from datetime import date
from typing import Optional

from pydantic import BaseModel, ConfigDict


class PatientBase(BaseModel):
    gender: Optional[str] = None
    date_of_birth: Optional[date] = None
    blood_group: Optional[str] = None
    phone: Optional[str] = None
    address: Optional[str] = None
    emergency_contact: Optional[str] = None


class PatientCreate(PatientBase):
    pass


class PatientUpdate(PatientBase):
    pass


class PatientResponse(PatientBase):
    id: int
    user_id: int

    model_config = ConfigDict(from_attributes=True)