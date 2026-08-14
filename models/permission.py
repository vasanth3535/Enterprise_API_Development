from sqlalchemy import Column, Integer, String

from database.database import Base


class Permission(Base):

    __tablename__ = "permissions"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    name = Column(
        String(100),
        unique=True,
        nullable=False
    )

    description = Column(
        String(255),
        nullable=True
    )


class UserPermission(Base):

    __tablename__ = "user_permissions"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    username = Column(
        String(100),
        nullable=False
    )

    permission_name = Column(
        String(100),
        nullable=False
    )