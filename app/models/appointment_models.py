from sqlalchemy import (
    Column,
    Enum,
    Integer,
    String,
    Date,
    Time,
    Text,
    ForeignKey,
)

from sqlalchemy.orm import relationship

from app.enums.appointment_status import AppointmentStatus
from app.models.base import Base
from sqlalchemy import Enum

class Appointment(Base):
    __tablename__ = "appointments"

    id = Column(Integer, primary_key=True, index=True)

    patient_id = Column(
        Integer,
        ForeignKey("patients.id", ondelete="CASCADE"),
        nullable=False,
    )

    doctor_id = Column(
        Integer,
        ForeignKey("doctors.id", ondelete="CASCADE"),
        nullable=False,
    )

    appointment_date = Column(
        Date,
        nullable=False,
    )

    appointment_time = Column(
        Time,
        nullable=False,
    )

    status = Column(
    Enum(AppointmentStatus),
    nullable=False,
    default=AppointmentStatus.PENDING,
    )

    reason = Column(
        Text,
        nullable=True,
    )

    doctor_notes = Column(
        Text,
        nullable=True,
    )

    patient = relationship(
        "Patient",
        back_populates="appointments",
    )

    doctor = relationship(
        "Doctor",
        back_populates="appointments",
    )