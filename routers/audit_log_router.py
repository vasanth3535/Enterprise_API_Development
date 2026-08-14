from fastapi import (
    APIRouter,
    Depends
)

from sqlalchemy.orm import Session

from database.database import get_db

from dependencies.auth import get_current_user

from models.user import User

from schemas.audit_log import AuditLogResponse

from services.audit_log_service import (
    get_audit_logs
)


router = APIRouter(
    prefix="/audit-logs",
    tags=["AUDIT LOGGING"]
)


@router.get(
    "",
    response_model=list[AuditLogResponse]
)
def get_all_audit_logs(
    db: Session = Depends(get_db),
    current_user: User = Depends(
        get_current_user
    )
):

    return get_audit_logs(db)