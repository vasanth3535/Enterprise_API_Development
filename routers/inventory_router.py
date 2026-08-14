from fastapi import (
    APIRouter,
    Depends,
    HTTPException
)

from datetime import datetime

from sqlalchemy.orm import Session

from database.database import get_db

from dependencies.auth import get_current_user

from models.user import User

from schemas.inventory import (
    ProductCreate,
    ProductResponse,
    ReservationCreate,
    ReservationResponse
)

from services.inventory_service import (
    create_product,
    get_products,
    create_reservation,
    get_reservations,
    get_reservation,
    confirm_reservation,
    cancel_reservation
)

router = APIRouter(
    prefix="/inventory",
    tags=["Inventory Reservation"]
)


@router.post(
    "/products",
    response_model=ProductResponse,
    status_code=201
)
def create_product_api(
    product_data: ProductCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    if product_data.total_stock < 0:

        raise HTTPException(
            status_code=400,
            detail="Stock cannot be negative"
        )

    product = create_product(
        db,
        product_data.name,
        product_data.total_stock
    )

    return product


@router.get(
    "/products",
    response_model=list[ProductResponse]
)
def get_products_api(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    return get_products(db)


@router.post(
    "/reservations",
    response_model=ReservationResponse,
    status_code=201
)
def create_reservation_api(
    reservation_data: ReservationCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    result = create_reservation(
        db,
        reservation_data.product_id,
        current_user.username,
        reservation_data.quantity
    )

    if result == "PRODUCT_NOT_FOUND":

        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    if result == "INVALID_QUANTITY":

        raise HTTPException(
            status_code=400,
            detail="Quantity must be greater than zero"
        )

    if result == "INSUFFICIENT_STOCK":

        raise HTTPException(
            status_code=409,
            detail="Insufficient available stock"
        )

    return result


@router.get(
    "/reservations",
    response_model=list[ReservationResponse]
)
def get_reservations_api(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    return get_reservations(db)


@router.put(
    "/reservations/{reservation_id}/confirm",
    response_model=ReservationResponse
)
def confirm_reservation_api(
    reservation_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    reservation = get_reservation(
        db,
        reservation_id
    )

    if reservation is None:

        raise HTTPException(
            status_code=404,
            detail="Reservation not found"
        )

    if reservation.reserved_by != current_user.username:

        raise HTTPException(
            status_code=403,
            detail="You can only confirm your own reservation"
        )

    if reservation.status != "RESERVED":

        raise HTTPException(
            status_code=400,
            detail="Reservation is no longer active"
        )

    if reservation.expires_at < datetime.utcnow():

        raise HTTPException(
            status_code=400,
            detail="Reservation has expired"
        )

    return confirm_reservation(
        db,
        reservation
    )


@router.delete(
    "/reservations/{reservation_id}",
    response_model=ReservationResponse
)
def cancel_reservation_api(
    reservation_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    reservation = get_reservation(
        db,
        reservation_id
    )

    if reservation is None:

        raise HTTPException(
            status_code=404,
            detail="Reservation not found"
        )

    if reservation.reserved_by != current_user.username:

        raise HTTPException(
            status_code=403,
            detail="You can only cancel your own reservation"
        )

    return cancel_reservation(
        db,
        reservation
    )