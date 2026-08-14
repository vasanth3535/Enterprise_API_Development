from datetime import datetime, timedelta

from sqlalchemy.orm import Session

from models.inventory import (
    Product,
    InventoryReservation
)


RESERVATION_MINUTES = 10


def create_product(
    db: Session,
    name: str,
    total_stock: int
):

    product = Product(
        name=name,
        total_stock=total_stock,
        available_stock=total_stock
    )

    db.add(product)
    db.commit()
    db.refresh(product)

    return product


def get_products(
    db: Session
):

    return (
        db.query(Product)
        .order_by(Product.id.desc())
        .all()
    )


def create_reservation(
    db: Session,
    product_id: int,
    username: str,
    quantity: int
):

    product = (
        db.query(Product)
        .filter(
            Product.id == product_id
        )
        .first()
    )

    if product is None:
        return "PRODUCT_NOT_FOUND"

    if quantity <= 0:
        return "INVALID_QUANTITY"

    if product.available_stock < quantity:
        return "INSUFFICIENT_STOCK"

    product.available_stock -= quantity

    expires_at = (
        datetime.utcnow()
        + timedelta(
            minutes=RESERVATION_MINUTES
        )
    )

    reservation = InventoryReservation(
        product_id=product_id,
        reserved_by=username,
        quantity=quantity,
        status="RESERVED",
        expires_at=expires_at
    )

    db.add(reservation)
    db.commit()
    db.refresh(reservation)

    return reservation


def get_reservations(
    db: Session
):

    return (
        db.query(InventoryReservation)
        .order_by(
            InventoryReservation.id.desc()
        )
        .all()
    )


def get_reservation(
    db: Session,
    reservation_id: int
):

    return (
        db.query(InventoryReservation)
        .filter(
            InventoryReservation.id
            == reservation_id
        )
        .first()
    )


def confirm_reservation(
    db: Session,
    reservation
):

    reservation.status = "CONFIRMED"

    db.commit()
    db.refresh(reservation)

    return reservation


def cancel_reservation(
    db: Session,
    reservation
):

    product = (
        db.query(Product)
        .filter(
            Product.id == reservation.product_id
        )
        .first()
    )

    if reservation.status == "RESERVED":

        if product is not None:

            product.available_stock += (
                reservation.quantity
            )

        reservation.status = "CANCELLED"

    db.commit()
    db.refresh(reservation)

    return reservation


def release_expired_reservations(
    db: Session
):

    now = datetime.utcnow()

    expired_reservations = (
        db.query(InventoryReservation)
        .filter(
            InventoryReservation.status == "RESERVED",
            InventoryReservation.expires_at < now
        )
        .all()
    )

    released_count = 0

    for reservation in expired_reservations:

        product = (
            db.query(Product)
            .filter(
                Product.id
                == reservation.product_id
            )
            .first()
        )

        if product is not None:

            product.available_stock += (
                reservation.quantity
            )

        reservation.status = "EXPIRED"

        released_count += 1

    db.commit()

    return released_count