from fastapi import (
    APIRouter,
    Depends
)

from sqlalchemy.orm import Session

from database.database import get_db

from schemas.health import HealthResponse

from services.health_service import (
    get_health_status
)


router = APIRouter(
    prefix="/health",
    tags=["Service Health Monitoring"]
)



@router.get(
    "",
    response_model=HealthResponse
)
def health_check(
    db: Session = Depends(get_db)
):

    return get_health_status(
        db
    )