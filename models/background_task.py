from datetime import datetime

from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    DateTime
)

from database.database import Base


class BackgroundTask(Base):

    __tablename__ = "background_tasks"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    task_name = Column(
        String(150),
        nullable=False
    )

    task_data = Column(
        Text,
        nullable=False
    )

    status = Column(
        String(30),
        default="QUEUED",
        nullable=False
    )

    result = Column(
        Text,
        nullable=True
    )

    error_message = Column(
        Text,
        nullable=True
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    started_at = Column(
        DateTime,
        nullable=True
    )

    completed_at = Column(
        DateTime,
        nullable=True
    )

    created_by = Column(
        String(100),
        nullable=False
    )