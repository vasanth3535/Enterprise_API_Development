from sqlalchemy.orm import Session

from models.customer_version import CustomerVersion


def create_customer_version(
    db: Session,
    customer,
    username: str
):

    last_version = (
        db.query(CustomerVersion)
        .filter(
            CustomerVersion.customer_id
            == customer.id
        )
        .order_by(
            CustomerVersion.version.desc()
        )
        .first()
    )

    if last_version is None:
        new_version = 1
    else:
        new_version = last_version.version + 1

    version_record = CustomerVersion(
        customer_id=customer.id,
        version=new_version,
        name=customer.name,
        email=customer.email,
        status=customer.status,
        updated_by=username
    )

    db.add(version_record)
    db.commit()
    db.refresh(version_record)

    return version_record


def get_customer_versions(
    db: Session,
    customer_id: int
):

    return (
        db.query(CustomerVersion)
        .filter(
            CustomerVersion.customer_id
            == customer_id
        )
        .order_by(
            CustomerVersion.version.desc()
        )
        .all()
    )