from sqlalchemy import Column, Integer, String, DateTime

from database.database import Base


class OTP(Base):

    __tablename__ = "otps"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    email = Column(
        String(100),
        nullable=False
    )

    otp = Column(
        String(6),
        nullable=False
    )

    expires_at = Column(
        DateTime,
        nullable=False
    )

    is_used = Column(
        String(10),
        default="NO"
    )