from sqlalchemy import Column, Integer, String, DateTime

from datetime import datetime

from database.database import Base


class ScheduledJobLog(Base):

    __tablename__ = "scheduled_job_logs"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    job_name = Column(
        String(100),
        nullable=False
    )

    message = Column(
        String(255),
        nullable=False
    )

    customer_count = Column(
        Integer,
        default=0
    )

    active_count = Column(
        Integer,
        default=0
    )

    executed_at = Column(
        DateTime,
        default=datetime.utcnow
    )