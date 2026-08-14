from fastapi import (
    APIRouter,
    Depends,
    File,
    HTTPException,
    UploadFile
)

from sqlalchemy.orm import Session

from database.database import get_db

from dependencies.auth import (
    get_current_user
)

from models.user import User

from services.import_service import (
    import_customers_from_csv
)


router = APIRouter(
    prefix="/import",
    tags=["DATA IMPORT"]
)


@router.post("/customers")
async def import_customers(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    if not file.filename.endswith(".csv"):

        raise HTTPException(
            status_code=400,
            detail="Only CSV files are allowed"
        )

    try:

        file_content = await file.read()

        result = import_customers_from_csv(
            db,
            file_content
        )

        return {
            "message": "Customer CSV imported successfully",
            "performed_by": current_user.username,
            "file_name": file.filename,
            "imported_count": result[
                "imported_count"
            ],
            "skipped_count": result[
                "skipped_count"
            ],
            "skipped_records": result[
                "skipped_records"
            ]
        }

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception as error:

        db.rollback()

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )