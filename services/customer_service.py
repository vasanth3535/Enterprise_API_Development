from sqlalchemy.orm import Session

from models.customer import Customer
from schemas.customer import CustomerCreate


def create_customer(
    db: Session,
    customer_data: CustomerCreate
):

    new_customer = Customer(
        name=customer_data.name,
        email=customer_data.email
    )

    db.add(new_customer)

    db.commit()

    db.refresh(new_customer)

    return new_customer


def get_customers(
    db: Session
):

    customers = db.query(
        Customer
    ).all()

    return customers


def filter_customers(
    db: Session,
    filters: list
):

    query = db.query(Customer)

    for filter_item in filters:

        field = filter_item.field
        operator = filter_item.operator
        value = filter_item.value

        if field not in [
            "name",
            "email",
            "status"
        ]:
            continue

        column = getattr(
            Customer,
            field
        )

        if operator == "equals":

            query = query.filter(
                column == value
            )

        elif operator == "contains":

            query = query.filter(
                column.contains(value)
            )

        elif operator == "starts_with":

            query = query.filter(
                column.startswith(value)
            )

        elif operator == "ends_with":

            query = query.filter(
                column.endswith(value)
            )

        elif operator == "gt":

            query = query.filter(
                column > value
            )

        elif operator == "lt":

            query = query.filter(
                column < value
            )

        elif operator == "gte":

            query = query.filter(
                column >= value
            )

        elif operator == "lte":

            query = query.filter(
                column <= value
            )

    return query.all()


def search_customers(
    db: Session,
    keyword: str | None,
    filters: list,
    sort_by: str,
    sort_order: str,
    page: int,
    limit: int
):

    query = db.query(Customer)

    # Keyword search

    if keyword:

        keyword_value = f"%{keyword}%"

        query = query.filter(
            (Customer.name.ilike(keyword_value))
            |
            (Customer.email.ilike(keyword_value))
        )

    # Multiple filters

    for filter_item in filters:

        field = filter_item.field
        operator = filter_item.operator
        value = filter_item.value

        if field not in [
            "name",
            "email",
            "status"
        ]:
            continue

        column = getattr(
            Customer,
            field
        )

        if operator == "equals":

            query = query.filter(
                column == value
            )

        elif operator == "contains":

            query = query.filter(
                column.contains(value)
            )

        elif operator == "starts_with":

            query = query.filter(
                column.startswith(value)
            )

        elif operator == "ends_with":

            query = query.filter(
                column.endswith(value)
            )

        elif operator == "gt":

            query = query.filter(
                column > value
            )

        elif operator == "lt":

            query = query.filter(
                column < value
            )

        elif operator == "gte":

            query = query.filter(
                column >= value
            )

        elif operator == "lte":

            query = query.filter(
                column <= value
            )

    # Total records before pagination

    total_records = query.count()

    # Sorting

    sort_column = getattr(
        Customer,
        sort_by
    )

    if sort_order.lower() == "desc":

        query = query.order_by(
            sort_column.desc()
        )

    else:

        query = query.order_by(
            sort_column.asc()
        )

    # Pagination

    skip = (
        page - 1
    ) * limit

    customers = query.offset(
        skip
    ).limit(
        limit
    ).all()

    total_pages = (
        total_records + limit - 1
    ) // limit

    return {
        "customers": customers,
        "total_records": total_records,
        "page": page,
        "limit": limit,
        "total_pages": total_pages
    }