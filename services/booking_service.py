from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from models.booking import Booking


def create_booking(
    db: Session,
    resource_name: str,
    username: str,
    booking_time
):

    booking = Booking(
        resource_name=resource_name,
        booked_by=username,
        booking_time=booking_time,
        status="BOOKED"
    )

    db.add(booking)

    try:

        db.commit()
        db.refresh(booking)

        return booking

    except IntegrityError:

        db.rollback()

        return None


def get_bookings(
    db: Session
):

    return (
        db.query(Booking)
        .order_by(
            Booking.id.desc()
        )
        .all()
    )


def get_booking(
    db: Session,
    booking_id: int
):

    return (
        db.query(Booking)
        .filter(
            Booking.id == booking_id
        )
        .first()
    )


def cancel_booking(
    db: Session,
    booking
):

    booking.status = "CANCELLED"

    db.commit()
    db.refresh(booking)

    return booking