from fastapi import (
    APIRouter,
    Depends,
    HTTPException
)

from sqlalchemy.orm import Session

from database.database import get_db

from dependencies.auth import (
    get_current_user
)
from models.user import User
from models.tenant import Tenant

from schemas.tenant import (
    TenantCreate,
    TenantResponse,
    TenantCustomerCreate,
    TenantCustomerResponse
)

from services.tenant_service import (
    create_tenant,
    get_all_tenants,
    get_user_tenant,
    create_tenant_customer,
    get_tenant_customers
)


router = APIRouter(
    prefix="/tenants",
    tags=["MULTI-TENANT API"]
)


@router.post(
    "",
    response_model=TenantResponse,
    status_code=201
)
def create_new_tenant(
    tenant_data: TenantCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        get_current_user
    )
):

    tenant = create_tenant(
        db,
        tenant_data
    )

    if tenant is None:

        raise HTTPException(
            status_code=400,
            detail="Company code already exists"
        )

    return tenant


@router.get(
    "",
    response_model=list[TenantResponse]
)
def get_tenants(
    db: Session = Depends(get_db),
    current_user: User = Depends(
        get_current_user
    )
):

    return get_all_tenants(db)


@router.put(
    "/assign-user/{username}/{tenant_id}"
)
def assign_user_to_tenant(
    username: str,
    tenant_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        get_current_user
    )
):

    tenant = (
        db.query(Tenant)
        .filter(
            Tenant.id == tenant_id
        )
        .first()
    )

    if tenant is None:

        raise HTTPException(
            status_code=404,
            detail="Tenant not found"
        )

    user = (
        db.query(User)
        .filter(
            User.username == username
        )
        .first()
    )

    if user is None:

        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    user.tenant_id = tenant_id

    db.commit()

    return {
        "message": "User assigned to tenant successfully",
        "username": username,
        "tenant_id": tenant_id
    }


@router.get(
    "/my-tenant",
    response_model=TenantResponse
)
def get_my_tenant(
    db: Session = Depends(get_db),
    current_user: User = Depends(
        get_current_user
    )
):

    tenant = get_user_tenant(
        db,
        current_user
    )

    if tenant is None:

        raise HTTPException(
            status_code=404,
            detail="User is not assigned to a tenant"
        )

    return tenant



@router.post(
    "/customers",
    response_model=TenantCustomerResponse,
    status_code=201
)
def create_customer_for_tenant(
    customer_data: TenantCustomerCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        get_current_user
    )
):

    if current_user.tenant_id is None:

        raise HTTPException(
            status_code=400,
            detail="User is not assigned to a tenant"
        )

    customer = create_tenant_customer(
        db,
        current_user,
        customer_data
    )

    return customer


@router.get(
    "/customers",
    response_model=list[TenantCustomerResponse]
)
def get_customers_for_tenant(
    db: Session = Depends(get_db),
    current_user: User = Depends(
        get_current_user
    )
):

    if current_user.tenant_id is None:

        raise HTTPException(
            status_code=400,
            detail="User is not assigned to a tenant"
        )

    return get_tenant_customers(
        db,
        current_user
    )