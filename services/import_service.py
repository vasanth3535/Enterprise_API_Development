import csv
import io

from sqlalchemy.orm import Session

from models.customer import Customer


def import_customers_from_csv(
    db: Session,
    file_content: bytes
):

    decoded_file = file_content.decode(
        "utf-8-sig"
    )

    csv_file = io.StringIO(
        decoded_file
    )

    reader = csv.DictReader(
        csv_file
    )

    required_columns = [
        "name",
        "email",
        "status"
    ]

    if not reader.fieldnames:

        raise ValueError(
            "CSV file is empty"
        )

    for column in required_columns:

        if column not in reader.fieldnames:

            raise ValueError(
                f"Missing CSV column: {column}"
            )

    imported_count = 0
    skipped_count = 0

    skipped_records = []

    customers_to_add = []

    for row in reader:

        name = row["name"].strip()
        email = row["email"].strip()
        status = row["status"].strip()

        if not name or not email:

            skipped_count += 1

            skipped_records.append(
                {
                    "email": email,
                    "reason": "Name or email is empty"
                }
            )

            continue

        existing_customer = (
            db.query(Customer)
            .filter(
                Customer.email == email
            )
            .first()
        )

        if existing_customer:

            skipped_count += 1

            skipped_records.append(
                {
                    "email": email,
                    "reason": "Email already exists"
                }
            )

            continue

        new_customer = Customer(
            name=name,
            email=email,
            status=status or "ACTIVE"
        )

        customers_to_add.append(
            new_customer
        )

    if customers_to_add:

        db.add_all(
            customers_to_add
        )

    db.commit()

    imported_count = len(
        customers_to_add
    )

    return {
        "imported_count": imported_count,
        "skipped_count": skipped_count,
        "skipped_records": skipped_records
    }