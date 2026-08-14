from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    UniqueConstraint
)

from datetime import datetime

from database.database import Base


class Booking(Base):

    __tablename__ = "bookings"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    resource_name = Column(
        String(100),
        nullable=False
    )

    booked_by = Column(
        String(100),
        nullable=False
    )

    booking_time = Column(
        DateTime,
        nullable=False
    )

    status = Column(
        String(20),
        default="BOOKED",
        nullable=False
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
        nullable=False
    )

    __table_args__ = (
        UniqueConstraint(
            "resource_name",
            "booking_time",
            name="unique_resource_booking"
        ),
    )