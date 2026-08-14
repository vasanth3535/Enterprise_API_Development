from sqlalchemy import Column, Integer, String, DateTime

from datetime import datetime

from database.database import Base


class Product(Base):

    __tablename__ = "inventory_products"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    name = Column(
        String(100),
        nullable=False
    )

    total_stock = Column(
        Integer,
        nullable=False
    )

    available_stock = Column(
        Integer,
        nullable=False
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
        nullable=False
    )


class InventoryReservation(Base):

    __tablename__ = "inventory_reservations"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    product_id = Column(
        Integer,
        nullable=False
    )

    reserved_by = Column(
        String(100),
        nullable=False
    )

    quantity = Column(
        Integer,
        nullable=False
    )

    status = Column(
        String(20),
        default="RESERVED",
        nullable=False
    )

    expires_at = Column(
        DateTime,
        nullable=False
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
        nullable=False
    )