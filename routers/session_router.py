from fastapi import (
    APIRouter,
    Depends,
    HTTPException
)

from sqlalchemy.orm import Session

from database.database import get_db

from dependencies.auth import get_current_user

from models.user import User

from schemas.session import (
    SessionResponse,
    SessionListResponse
)

from services.session_service import (
    get_active_sessions,
    revoke_session
)


router = APIRouter(
    prefix="/sessions",
    tags=["SESSION MANAGEMENT"]
)


@router.get(
    "",
    response_model=SessionListResponse
)
def view_active_sessions(
    db: Session = Depends(get_db),
    current_user: User = Depends(
        get_current_user
    )
):

    sessions = get_active_sessions(
        db,
        current_user.username
    )

    return {
        "message": "Active sessions retrieved successfully",
        "username": current_user.username,
        "sessions": sessions
    }


@router.delete(
    "/{session_id}",
    response_model=SessionResponse
)
def revoke_user_session(
    session_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        get_current_user
    )
):

    session = revoke_session(
        db,
        current_user.username,
        session_id
    )

    if session is None:

        raise HTTPException(
            status_code=404,
            detail="Active session not found"
        )

    return session