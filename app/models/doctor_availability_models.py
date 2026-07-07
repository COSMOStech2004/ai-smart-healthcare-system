from sqlalchemy import (
    Column,
    Integer,
    Time,
    Boolean,
    ForeignKey,
    String,
)

from sqlalchemy.orm import relationship

from app.models.base import Base


class DoctorAvailability(Base):
    __tablename__ = "doctor_availability"

    id = Column(Integer, primary_key=True, index=True)

    doctor_id = Column(
        Integer,
        ForeignKey("doctors.id", ondelete="CASCADE"),
        nullable=False,
    )

    day_of_week = Column(
        String(15),
        nullable=False,
    )

    start_time = Column(
        Time,
        nullable=False,
    )

    end_time = Column(
        Time,
        nullable=False,
    )

    is_available = Column(
        Boolean,
        default=True,
        nullable=False,
    )

    doctor = relationship(
        "Doctor",
        back_populates="availability",
    )