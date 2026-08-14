from fastapi import (
    Depends,
    HTTPException,
    status
)

from sqlalchemy.orm import Session

from database.database import get_db

from dependencies.auth import (
    get_current_user
)

from models.user import User

from services.permission_service import (
    user_has_permission
)


def require_permission(
    permission_name: str
):

    def permission_checker(
        current_user: User = Depends(
            get_current_user
        ),
        db: Session = Depends(
            get_db
        )
    ):

        has_permission = user_has_permission(
            db,
            current_user.username,
            permission_name
        )

        if not has_permission:

            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Permission required: {permission_name}"
            )

        return current_user

    return permission_checker