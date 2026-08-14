from sqlalchemy import Column, Integer, String, DateTime

from datetime import datetime

from database.database import Base


class CustomerVersion(Base):

    __tablename__ = "customer_versions"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    customer_id = Column(
        Integer,
        nullable=False
    )

    version = Column(
        Integer,
        nullable=False
    )

    name = Column(
        String(100),
        nullable=False
    )

    email = Column(
        String(100),
        nullable=False
    )

    status = Column(
        String(20),
        nullable=False
    )

    updated_by = Column(
        String(100),
        nullable=False
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
        nullable=False
    )