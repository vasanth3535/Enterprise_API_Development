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

from schemas.bulk import (
    BulkCustomerRequest
)

from services.bulk_service import (
    bulk_customer_operation
)


router = APIRouter(
    prefix="/bulk",
    tags=["BULK OPERATIONS"]
)


@router.post("/customers")
def bulk_customers(
    bulk_data: BulkCustomerRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    if not bulk_data.customers:

        raise HTTPException(
            status_code=400,
            detail="Customer list cannot be empty"
        )

    try:

        result = bulk_customer_operation(
            db,
            bulk_data
        )

        inserted_data = []

        for customer in result["inserted"]:

            inserted_data.append(
                {
                    "id": customer.id,
                    "name": customer.name,
                    "email": customer.email,
                    "status": customer.status
                }
            )

        updated_data = []

        for customer in result["updated"]:

            updated_data.append(
                {
                    "id": customer.id,
                    "name": customer.name,
                    "email": customer.email,
                    "status": customer.status
                }
            )

        return {
            "message": "Bulk operation completed successfully",
            "performed_by": current_user.username,
            "inserted_count": len(
                inserted_data
            ),
            "updated_count": len(
                updated_data
            ),
            "inserted": inserted_data,
            "updated": updated_data
        }

    except ValueError as error:

        raise HTTPException(
            status_code=404,
            detail=str(error)
        )

    except Exception as error:

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )