from sqlalchemy import Column, Integer, String

from database.database import Base


class TenantCustomer(Base):

    __tablename__ = "tenant_customers"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    tenant_id = Column(
        Integer,
        nullable=False,
        index=True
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
        default="ACTIVE"
    )