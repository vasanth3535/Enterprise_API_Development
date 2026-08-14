from fastapi import (
    APIRouter,
    Depends,
    Query
)

from fastapi.responses import (
    StreamingResponse
)

from sqlalchemy.orm import Session

from database.database import get_db

from dependencies.auth import (
    get_current_user
)

from models.user import User

from services.export_service import (
    export_customers_to_csv
)


router = APIRouter(
    prefix="/export",
    tags=["DATA EXPORT"]
)


@router.get("/customers")
def export_customers(
    name: str | None = Query(
        default=None
    ),
    email: str | None = Query(
        default=None
    ),
    status: str | None = Query(
        default=None
    ),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    csv_data, count = (
        export_customers_to_csv(
            db,
            name,
            email,
            status
        )
    )

    file = iter(
        [csv_data]
    )

    return StreamingResponse(
        file,
        media_type="text/csv",
        headers={
            "Content-Disposition":
                "attachment; filename=customers_export.csv"
        }
    )