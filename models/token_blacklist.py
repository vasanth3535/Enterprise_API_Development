from sqlalchemy import Column, Integer, String, DateTime

from database.database import Base


class TokenBlacklist(Base):

    __tablename__ = "token_blacklist"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    token = Column(
        String(500),
        unique=True,
        nullable=False
    )

    username = Column(
        String(100),
        nullable=False
    )

    blacklisted_at = Column(
        DateTime,
        nullable=False
    )