from fastapi import (
    APIRouter,
    Depends,
    Query,
    HTTPException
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
from models.customer import Customer
from models.customer_version import CustomerVersion

from schemas.customer import CustomerCreate

from schemas.filter import CustomerFilter

from schemas.customer_version import (
    CustomerVersionResponse
)

from services.customer_service import (
    create_customer,
    get_customers,
    filter_customers,
    search_customers
)

from services.audit_log_service import (
    create_audit_log
)

from services.customer_version_service import (
    get_customer_versions
)

# ==================================================
# MODULE 26 - CACHE
# ==================================================

from services.customer_cache_service import (
    get_customer_cache,
    set_customer_cache,
    invalidate_customer_cache
)


router = APIRouter(
    prefix="/customers",
    tags=["V1 - Customers"]
)


# ==================================================
# CUSTOMER RESPONSE HELPER
# ==================================================

def customer_to_dict(customer):

    return {
        "id": customer.id,
        "name": customer.name,
        "email": customer.email,
        "status": customer.status
    }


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

    # MODULE 26
    # CUSTOMER DATA CHANGED
    # INVALIDATE OLD CACHE

    invalidate_customer_cache()

    # MODULE 15
    create_audit_log(
        db,
        current_user.username,
        "CREATE"
    )

    return {
        "message": "Customer created successfully",
        "api_version": "v1",
        "created_by": current_user.username,
        "data": customer_to_dict(customer)
    }


# ==================================================
# GET CUSTOMERS
# ==================================================

@router.get("/")
def get_customers_api(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    # ==================================================
    # MODULE 26 - CHECK REDIS CACHE
    # ==================================================

    cached_customers = get_customer_cache()

    # ==================================================
    # CACHE HIT
    # ==================================================

    if cached_customers is not None:

        return {
            "message": "Customers fetched from cache",
            "api_version": "v1",
            "source": "REDIS_CACHE",
            "requested_by": current_user.username,
            "data": cached_customers
        }

    # ==================================================
    # CACHE MISS
    # ==================================================

    customers = get_customers(
        db
    )

    # ==================================================
    # SAVE DATABASE DATA INTO REDIS
    # ==================================================

    set_customer_cache(
        customers
    )

    return {
        "message": "Customers fetched from database",
        "api_version": "v1",
        "source": "DATABASE",
        "requested_by": current_user.username,
        "data": [
            customer_to_dict(customer)
            for customer in customers
        ]
    }


# ==================================================
# GET PROFILE
# ==================================================

@router.get("/profile")
def get_profile(
    current_user: User = Depends(get_current_user)
):

    return {
        "message": "Authenticated user",
        "api_version": "v1",
        "user": {
            "id": current_user.id,
            "username": current_user.username,
            "email": current_user.email,
            "role": current_user.role
        }
    }


# ==================================================
# UPDATE CUSTOMER
# ==================================================

@router.put("/{customer_id}")
def update_customer_api(
    customer_id: int,
    customer_data: CustomerCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    customer = (
        db.query(Customer)
        .filter(
            Customer.id == customer_id
        )
        .first()
    )

    if customer is None:

        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    # ==================================================
    # MODULE 16 - SAVE OLD VERSION
    # ==================================================

    old_name = customer.name
    old_email = customer.email
    old_status = customer.status

    customer.name = customer_data.name
    customer.email = customer_data.email

    db.commit()
    db.refresh(customer)

    # ==================================================
    # CREATE VERSION HISTORY
    # ==================================================

    history = (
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

    if history is None:

        version_number = 1

    else:

        version_number = (
            history.version + 1
        )

    version_record = CustomerVersion(
        customer_id=customer.id,
        version=version_number,
        name=old_name,
        email=old_email,
        status=old_status,
        updated_by=current_user.username
    )

    db.add(version_record)

    db.commit()

    db.refresh(
        version_record
    )

    # ==================================================
    # MODULE 26 - INVALIDATE CACHE
    # ==================================================

    invalidate_customer_cache()

    # ==================================================
    # MODULE 15 - AUDIT LOG
    # ==================================================

    create_audit_log(
        db,
        current_user.username,
        "UPDATE"
    )

    return {
        "message": "Customer updated successfully",
        "api_version": "v1",
        "updated_by": current_user.username,
        "data": customer_to_dict(customer),
        "version_saved": version_number
    }


# ==================================================
# DELETE CUSTOMER
# ==================================================

@router.delete("/{customer_id}")
def delete_customer_api(
    customer_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    customer = (
        db.query(Customer)
        .filter(
            Customer.id == customer_id
        )
        .first()
    )

    if customer is None:

        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    deleted_customer = customer_to_dict(
        customer
    )

    db.delete(customer)

    db.commit()

    # ==================================================
    # MODULE 26 - INVALIDATE CACHE
    # ==================================================

    invalidate_customer_cache()

    # ==================================================
    # MODULE 15 - AUDIT LOG
    # ==================================================

    create_audit_log(
        db,
        current_user.username,
        "DELETE"
    )

    return {
        "message": "Customer deleted successfully",
        "api_version": "v1",
        "deleted_by": current_user.username,
        "data": deleted_customer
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

    for index in range(
        len(fields)
    ):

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
        "api_version": "v1",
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
        "data": [
            customer_to_dict(customer)
            for customer in customers
        ]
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

    for index in range(
        len(fields)
    ):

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
        "api_version": "v1",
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
        "data": [
            customer_to_dict(customer)
            for customer in result["customers"]
        ]
    }


# ==================================================
# GET CUSTOMER VERSION HISTORY
# ==================================================

@router.get(
    "/{customer_id}/history",
    response_model=list[CustomerVersionResponse]
)
def get_customer_history(
    customer_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    customer = (
        db.query(Customer)
        .filter(
            Customer.id == customer_id
        )
        .first()
    )

    if customer is None:

        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    history = get_customer_versions(
        db,
        customer_id
    )

    return history