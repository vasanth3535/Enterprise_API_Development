from sqlalchemy import Column, Integer, String

from database.database import Base


class Tenant(Base):

    __tablename__ = "tenants"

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

    company_code = Column(
        String(50),
        unique=True,
        nullable=False
    )

    is_active = Column(
        String(10),
        default="YES"
    )