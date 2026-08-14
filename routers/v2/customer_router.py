from fastapi import (
    APIRouter,
    Depends,
    Query
)

from sqlalchemy.orm import Session

from database.database import get_db

from dependencies.auth import get_current_user

from dependencies.validation import (
    validate_filter_parameters,
    validate_sort_field,
    validate_sort_order,
    validate_pagination
)

from models.user import User

from schemas.customer import CustomerCreate

from schemas.filter import CustomerFilter

from services.customer_service import (
    create_customer,
    get_customers,
    filter_customers,
    search_customers
)

from services.audit_log_service import (
    create_audit_log
)


router = APIRouter(
    prefix="/customers",
    tags=["V2 - Customers"]
)


# ==================================================
# CREATE CUSTOMER
# ==================================================

@router.post("/")
def create_customer_api(
    customer_data: CustomerCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    customer = create_customer(
        db,
        customer_data
    )

    create_audit_log(
        db,
        current_user.username,
        "CREATE"
    )

    return {
        "message": "Customer created successfully",
        "api_version": "v2",
        "created_by": current_user.username,
        "data": customer
    }


# ==================================================
# GET CUSTOMERS
# ==================================================

@router.get("/")
def get_customers_api(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    customers = get_customers(db)

    return {
        "message": "Customers fetched successfully",
        "api_version": "v2",
        "requested_by": current_user.username,
        "data": customers
    }


# ==================================================
# PROFILE
# ==================================================

@router.get("/profile")
def get_profile(
    current_user: User = Depends(get_current_user)
):

    return {
        "message": "Authenticated user",
        "api_version": "v2",
        "user": {
            "id": current_user.id,
            "username": current_user.username,
            "email": current_user.email,
            "role": current_user.role
        }
    }


# ==================================================
# DYNAMIC FILTER
# ==================================================

@router.get("/filter")
def filter_customer_api(
    fields: list[str] = Query(
        ...,
        description="Customer fields to filter"
    ),
    operators: list[str] = Query(
        ...,
        description="Operators for each field"
    ),
    values: list[str] = Query(
        ...,
        description="Values for each field"
    ),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    validate_filter_parameters(
        fields,
        operators,
        values
    )

    filters = []

    for index in range(len(fields)):

        filters.append(
            CustomerFilter(
                field=fields[index],
                operator=operators[index],
                value=values[index]
            )
        )

    customers = filter_customers(
        db,
        filters
    )

    return {
        "message": "Customers filtered successfully",
        "api_version": "v2",
        "requested_by": current_user.username,
        "filters": [
            {
                "field": item.field,
                "operator": item.operator,
                "value": item.value
            }
            for item in filters
        ],
        "count": len(customers),
        "data": customers
    }


# ==================================================
# ADVANCED SEARCH
# ==================================================

@router.get("/search")
def search_customer_api(
    keyword: str | None = Query(
        default=None,
        description="Search name or email"
    ),
    fields: list[str] | None = Query(
        default=None,
        description="Fields to filter"
    ),
    operators: list[str] | None = Query(
        default=None,
        description="Filter operators"
    ),
    values: list[str] | None = Query(
        default=None,
        description="Filter values"
    ),
    sort_by: str = Query(
        default="id",
        description="Sort field"
    ),
    sort_order: str = Query(
        default="asc",
        description="asc or desc"
    ),
    page: int = Query(
        default=1,
        description="Page number"
    ),
    limit: int = Query(
        default=10,
        description="Records per page"
    ),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    if fields is None:
        fields = []

    if operators is None:
        operators = []

    if values is None:
        values = []

    if fields:

        validate_filter_parameters(
            fields,
            operators,
            values
        )

    validate_sort_field(
        sort_by
    )

    validate_sort_order(
        sort_order
    )

    validate_pagination(
        page,
        limit
    )

    filters = []

    for index in range(len(fields)):

        filters.append(
            CustomerFilter(
                field=fields[index],
                operator=operators[index],
                value=values[index]
            )
        )

    result = search_customers(
        db=db,
        keyword=keyword,
        filters=filters,
        sort_by=sort_by,
        sort_order=sort_order,
        page=page,
        limit=limit
    )

    return {
        "message": "Advanced customer search completed",
        "api_version": "v2",
        "requested_by": current_user.username,
        "keyword": keyword,
        "filters": [
            {
                "field": item.field,
                "operator": item.operator,
                "value": item.value
            }
            for item in filters
        ],
        "sort_by": sort_by,
        "sort_order": sort_order,
        "page": result["page"],
        "limit": result["limit"],
        "total_records": result["total_records"],
        "total_pages": result["total_pages"],
        "data": result["customers"]
    }