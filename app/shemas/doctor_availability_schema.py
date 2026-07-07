from datetime import time
from typing import Optional

from pydantic import BaseModel, ConfigDict, field_validator


class DoctorAvailabilityBase(BaseModel):
    day_of_week: str
    start_time: time
    end_time: time
    is_available: bool = True

    @field_validator("end_time")
    @classmethod
    def validate_time(cls, end_time: time, info):
        start_time = info.data.get("start_time")

        if start_time and end_time <= start_time:
            raise ValueError("End time must be greater than start time.")

        return end_time


class DoctorAvailabilityCreate(DoctorAvailabilityBase):
    pass


class DoctorAvailabilityUpdate(BaseModel):
    day_of_week: Optional[str] = None
    start_time: Optional[time] = None
    end_time: Optional[time] = None
    is_available: Optional[bool] = None

    @field_validator("end_time")
    @classmethod
    def validate_time(cls, end_time: Optional[time], info):
        start_time = info.data.get("start_time")

        if (
            start_time is not None
            and end_time is not None
            and end_time <= start_time
        ):
            raise ValueError("End time must be greater than start time.")

        return end_time


class DoctorAvailabilityResponse(DoctorAvailabilityBase):
    id: int
    doctor_id: int

    model_config = ConfigDict(from_attributes=True)