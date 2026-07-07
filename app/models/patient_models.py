from sqlalchemy import (
    Column,
    Integer,
    String,
    Date,
    ForeignKey,
)
from sqlalchemy.orm import relationship

from app.models.base import Base


class Patient(Base):
    __tablename__ = "patients"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id", ondelete="CASCADE"),
        nullable=False,
        unique=True,
    )

    gender = Column(String(20), nullable=True)

    date_of_birth = Column(Date, nullable=True)

    blood_group = Column(String(5), nullable=True)

    phone = Column(String(20), nullable=True)

    address = Column(String(255), nullable=True)

    emergency_contact = Column(String(20), nullable=True)

    user = relationship(
        "User",
        back_populates="patient",
    )

    appointments = relationship(
        "Appointment",
        back_populates="patient",
        cascade="all, delete-orphan",
    )