from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    DateTime
)

from datetime import datetime

from database.database import Base


class WebhookEvent(Base):

    __tablename__ = "webhook_events"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    event_id = Column(
        String(100),
        unique=True,
        nullable=False,
        index=True
    )

    event_type = Column(
        String(100),
        nullable=False
    )

    payload = Column(
        Text,
        nullable=False
    )

    status = Column(
        String(30),
        default="PROCESSED",
        nullable=False
    )

    retry_count = Column(
        Integer,
        default=0,
        nullable=False
    )

    last_error = Column(
        Text,
        nullable=True
    )

    received_at = Column(
        DateTime,
        default=datetime.utcnow,
        nullable=False
    )

    last_retry_at = Column(
        DateTime,
        nullable=True
    )