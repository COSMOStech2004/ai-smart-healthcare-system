from decimal import Decimal
from typing import Optional

from pydantic import BaseModel, ConfigDict


class DoctorBase(BaseModel):
    specialization: str
    qualification: str
    experience_years: int
    consultation_fee: Decimal
    hospital_name: Optional[str] = None
    license_number: str
    phone: Optional[str] = None
    bio: Optional[str] = None


class DoctorCreate(DoctorBase):
    pass


class DoctorUpdate(BaseModel):
    specialization: Optional[str] = None
    qualification: Optional[str] = None
    experience_years: Optional[int] = None
    consultation_fee: Optional[Decimal] = None
    hospital_name: Optional[str] = None
    phone: Optional[str] = None
    bio: Optional[str] = None


class DoctorResponse(DoctorBase):
    id: int
    user_id: int

    model_config = ConfigDict(from_attributes=True)