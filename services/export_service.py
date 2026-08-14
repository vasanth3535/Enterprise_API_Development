import csv
import io

from sqlalchemy.orm import Session

from models.customer import Customer


def export_customers_to_csv(
    db: Session,
    name: str | None = None,
    email: str | None = None,
    status: str | None = None
):

    query = db.query(
        Customer
    )

    if name:

        query = query.filter(
            Customer.name.ilike(
                f"%{name}%"
            )
        )

    if email:

        query = query.filter(
            Customer.email.ilike(
                f"%{email}%"
            )
        )

    if status:

        query = query.filter(
            Customer.status == status
        )

    customers = query.all()

    output = io.StringIO()

    writer = csv.writer(
        output
    )

    writer.writerow(
        [
            "id",
            "name",
            "email",
            "status"
        ]
    )

    for customer in customers:

        writer.writerow(
            [
                customer.id,
                customer.name,
                customer.email,
                customer.status
            ]
        )

    return output.getvalue(), len(
        customers
    )