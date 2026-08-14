from sqlalchemy.orm import Session

from models.customer import Customer

from schemas.bulk import (
    BulkCustomerRequest
)


def bulk_customer_operation(
    db: Session,
    bulk_data: BulkCustomerRequest
):

    inserted_customers = []
    updated_customers = []

    try:

        for customer_data in bulk_data.customers:



            if customer_data.id is not None:

                customer = db.query(
                    Customer
                ).filter(
                    Customer.id == customer_data.id
                ).first()

                if customer is None:

                    raise ValueError(
                        f"Customer with id "
                        f"{customer_data.id} not found"
                    )

                customer.name = customer_data.name
                customer.email = customer_data.email

                updated_customers.append(
                    customer
                )



            else:

                new_customer = Customer(
                    name=customer_data.name,
                    email=customer_data.email
                )

                db.add(
                    new_customer
                )

                inserted_customers.append(
                    new_customer
                )

        db.commit()



        for customer in inserted_customers:

            db.refresh(
                customer
            )



        for customer in updated_customers:

            db.refresh(
                customer
            )

        return {
            "inserted": inserted_customers,
            "updated": updated_customers
        }

    except Exception:

        db.rollback()

        raise