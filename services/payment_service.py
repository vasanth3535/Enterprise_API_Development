from sqlalchemy.orm import Session

from models.payment import Payment


def get_payment_by_key(
    db: Session,
    idempotency_key: str
):

    return (
        db.query(Payment)
        .filter(
            Payment.idempotency_key
            == idempotency_key
        )
        .first()
    )


def create_payment(
    db: Session,
    order_id: str,
    amount: float,
    payment_method: str,
    idempotency_key: str,
    username: str
):

    existing_payment = get_payment_by_key(
        db,
        idempotency_key
    )

    if existing_payment is not None:

        return existing_payment, False

    payment = Payment(
        order_id=order_id,
        amount=amount,
        payment_method=payment_method,
        status="SUCCESS",
        idempotency_key=idempotency_key,
        paid_by=username
    )

    db.add(payment)
    db.commit()
    db.refresh(payment)

    return payment, True


def get_payments(
    db: Session
):

    return (
        db.query(Payment)
        .order_by(
            Payment.id.desc()
        )
        .all()
    )


def get_payment(
    db: Session,
    payment_id: int
):

    return (
        db.query(Payment)
        .filter(
            Payment.id == payment_id
        )
        .first()
    )