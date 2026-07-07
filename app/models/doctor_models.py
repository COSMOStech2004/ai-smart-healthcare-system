from sqlalchemy import (
    Column,
    Integer,
    String,
    ForeignKey,
    Numeric,
)

from sqlalchemy.orm import relationship

from app.models.base import Base


class Doctor(Base):
    __tablename__ = "doctors"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        unique=True,
    )

    specialization = Column(String(100), nullable=False)

    qualification = Column(String(150), nullable=False)

    experience_years = Column(Integer, nullable=False)

    consultation_fee = Column(
        Numeric(10, 2),
        nullable=False,
        default=0,
    )

    hospital_name = Column(String(150), nullable=True)

    license_number = Column(
        String(100),
        nullable=False,
        unique=True,
    )

    phone = Column(String(20), nullable=True)

    bio = Column(String(500), nullable=True)

    user = relationship(
        "User",
        back_populates="doctor",
    )

    availability = relationship(
        "DoctorAvailability",
        back_populates="doctor",
        cascade="all, delete-orphan",
    )

    appointments = relationship(
        "Appointment",
        back_populates="doctor",
        cascade="all, delete-orphan",
    )