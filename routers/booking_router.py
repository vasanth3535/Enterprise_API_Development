from fastapi import (
    APIRouter,
    Depends,
    HTTPException
)

from sqlalchemy.orm import Session

from database.database import get_db

from dependencies.auth import get_current_user

from models.user import User

from schemas.booking import (
    BookingCreate,
    BookingResponse
)

from services.booking_service import (
    create_booking,
    get_bookings,
    get_booking,
    cancel_booking
)

router = APIRouter(
    prefix="/bookings",
    tags=["Concurrent Booking"]
)


@router.post(
    "",
    response_model=BookingResponse,
    status_code=201
)
def create_booking_api(
    booking_data: BookingCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    booking = create_booking(
        db,
        booking_data.resource_name,
        current_user.username,
        booking_data.booking_time
    )

    if booking is None:

        raise HTTPException(
            status_code=409,
            detail="This resource is already booked for this time"
        )

    return booking


@router.get(
    "",
    response_model=list[BookingResponse]
)
def get_all_bookings(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    return get_bookings(db)


@router.get(
    "/{booking_id}",
    response_model=BookingResponse
)
def get_one_booking(
    booking_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    booking = get_booking(
        db,
        booking_id
    )

    if booking is None:

        raise HTTPException(
            status_code=404,
            detail="Booking not found"
        )

    return booking


@router.delete(
    "/{booking_id}",
    response_model=BookingResponse
)
def delete_booking(
    booking_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    booking = get_booking(
        db,
        booking_id
    )

    if booking is None:

        raise HTTPException(
            status_code=404,
            detail="Booking not found"
        )

    if booking.booked_by != current_user.username:

        raise HTTPException(
            status_code=403,
            detail="You can only cancel your own booking"
        )

    booking = cancel_booking(
        db,
        booking
    )

    return booking