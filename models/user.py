from sqlalchemy import Column, Integer, String

from database.database import Base


class User(Base):

    __tablename__ = "users"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    username = Column(
        String(100),
        unique=True,
        nullable=False
    )

    email = Column(
        String(100),
        unique=True,
        nullable=False
    )

    password = Column(
        String(255),
        nullable=False
    )

    role = Column(
        String(50),
        default="USER"
    )

    is_active = Column(
        String(10),
        default="YES"
    )

    tenant_id = Column(
        Integer,
        nullable=True
    )