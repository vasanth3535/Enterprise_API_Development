from fastapi import (
    APIRouter,
    Depends,
    Header,
    HTTPException
)

from sqlalchemy.orm import Session

from database.database import get_db

from dependencies.auth import get_current_user

from models.user import User

from schemas.payment import (
    PaymentCreate,
    PaymentResponse
)

from services.payment_service import (
    create_payment,
    get_payments,
    get_payment
)

router = APIRouter(
    prefix="/payments",
    tags=["Idempotency"]
)


@router.post(
    "",
    response_model=PaymentResponse,
    status_code=201
)
def create_payment_api(
    payment_data: PaymentCreate,
    idempotency_key: str = Header(
        ...,
        description="Unique key for this payment request"
    ),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    if not idempotency_key.strip():

        raise HTTPException(
            status_code=400,
            detail="Idempotency-Key cannot be empty"
        )

    if payment_data.amount <= 0:

        raise HTTPException(
            status_code=400,
            detail="Payment amount must be greater than zero"
        )

    payment, is_new = create_payment(
        db,
        payment_data.order_id,
        payment_data.amount,
        payment_data.payment_method,
        idempotency_key,
        current_user.username
    )

    return payment


@router.get(
    "",
    response_model=list[PaymentResponse]
)
def get_all_payments(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    return get_payments(db)


@router.get(
    "/{payment_id}",
    response_model=PaymentResponse
)
def get_one_payment(
    payment_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    payment = get_payment(
        db,
        payment_id
    )

    if payment is None:

        raise HTTPException(
            status_code=404,
            detail="Payment not found"
        )

    return payment