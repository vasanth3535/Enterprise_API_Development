from sqlalchemy import func
from sqlalchemy.orm import Session

from models.customer import Customer


ALLOWED_FIELDS = [
    "name",
    "email",
    "status"
]


def find_duplicate_customers(
    db: Session,
    field: str
):

    if field not in ALLOWED_FIELDS:

        raise ValueError(
            f"Invalid field: {field}"
        )

    column = getattr(
        Customer,
        field
    )

    duplicate_records = (
        db.query(
            column,
            func.count(Customer.id)
        )
        .group_by(column)
        .having(
            func.count(Customer.id) > 1
        )
        .all()
    )

    duplicates = []

    for value, count in duplicate_records:

        duplicates.append(
            {
                "field": field,
                "value": value,
                "count": count
            }
        )

    return duplicates