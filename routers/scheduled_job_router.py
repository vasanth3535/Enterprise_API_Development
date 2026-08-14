from fastapi import (
    APIRouter,
    Depends
)

from sqlalchemy.orm import Session

from database.database import get_db

from dependencies.auth import (
    get_current_user
)

from models.user import User

from models.scheduled_job import (
    ScheduledJobLog
)

from schemas.scheduled_job import (
    ScheduledJobResponse,
    ScheduledJobStatusResponse
)

from services.scheduled_job_service import (
    run_customer_status_job
)


router = APIRouter(
    prefix="/scheduled-jobs",
    tags=["SCHEDULED JOBS"]
)


@router.post(
    "/run",
    response_model=ScheduledJobResponse
)
def run_job_manually(
    db: Session = Depends(get_db),
    current_user: User = Depends(
        get_current_user
    )
):

    job_log = run_customer_status_job(
        db
    )

    return job_log


@router.get(
    "/status",
    response_model=ScheduledJobStatusResponse
)
def get_job_status(
    db: Session = Depends(get_db),
    current_user: User = Depends(
        get_current_user
    )
):

    logs = (
        db.query(ScheduledJobLog)
        .order_by(
            ScheduledJobLog.id.desc()
        )
        .limit(10)
        .all()
    )

    return {
        "message": "Scheduled job status",
        "checked_by": current_user.username,
        "records": logs
    }