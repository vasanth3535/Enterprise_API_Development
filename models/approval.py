from sqlalchemy import Column, Integer, String, DateTime

from datetime import datetime

from database.database import Base


class Approval(Base):

    __tablename__ = "approvals"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    customer_id = Column(
        Integer,
        nullable=False
    )

    requested_by = Column(
        String(100),
        nullable=False
    )

    approval_level = Column(
        Integer,
        nullable=False
    )

    status = Column(
        String(20),
        default="PENDING",
        nullable=False
    )

    approved_by = Column(
        String(100),
        nullable=True
    )

    comments = Column(
        String(255),
        nullable=True
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
        nullable=False
    )

    updated_at = Column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
        nullable=False
    )