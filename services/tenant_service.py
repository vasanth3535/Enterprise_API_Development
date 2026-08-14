from sqlalchemy.orm import Session

from models.tenant import Tenant

from models.user import User

from models.tenant_customer import TenantCustomer



def create_tenant(
    db: Session,
    tenant_data
):

    existing_tenant = (
        db.query(Tenant)
        .filter(
            Tenant.company_code ==
            tenant_data.company_code
        )
        .first()
    )

    if existing_tenant:

        return None

    tenant = Tenant(
        name=tenant_data.name,
        company_code=tenant_data.company_code
    )

    db.add(tenant)

    db.commit()

    db.refresh(tenant)

    return tenant



def get_all_tenants(
    db: Session
):

    return (
        db.query(Tenant)
        .order_by(
            Tenant.id
        )
        .all()
    )

def get_user_tenant(
    db: Session,
    user: User
):

    if user.tenant_id is None:

        return None

    return (
        db.query(Tenant)
        .filter(
            Tenant.id ==
            user.tenant_id
        )
        .first()
    )



def create_tenant_customer(
    db: Session,
    user: User,
    customer_data
):

    if user.tenant_id is None:

        return None

    customer = TenantCustomer(
        tenant_id=user.tenant_id,
        name=customer_data.name,
        email=customer_data.email,
        status="ACTIVE"
    )

    db.add(customer)

    db.commit()

    db.refresh(customer)

    return customer


def get_tenant_customers(
    db: Session,
    user: User
):

    if user.tenant_id is None:

        return []

    return (
        db.query(TenantCustomer)
        .filter(
            TenantCustomer.tenant_id ==
            user.tenant_id
        )
        .order_by(
            TenantCustomer.id
        )
        .all()
    )