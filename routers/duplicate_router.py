from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    Query
)

from sqlalchemy.orm import Session

from database.database import get_db

from dependencies.auth import get_current_user

from models.user import User

from services.duplicate_service import (
    find_duplicate_customers
)


router = APIRouter(
    prefix="/duplicates",
    tags=["DUPLICATE DETECTION"]
)


@router.get("/customers")
def detect_duplicate_customers(
    field: str = Query(
        ...,
        description="Field to check for duplicates"
    ),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    try:

        duplicates = find_duplicate_customers(
            db,
            field
        )

        return {
            "message": "Duplicate detection completed",
            "performed_by": current_user.username,
            "field_checked": field,
            "duplicate_count": len(duplicates),
            "duplicates": duplicates
        }

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )