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

from schemas.permission import (
    PermissionCreate,
    PermissionResponse,
    PermissionAssign,
    PermissionAssignResponse,
    MyPermissionResponse
)

from services.permission_service import (
    create_permission,
    get_all_permissions,
    assign_permission,
    get_user_permissions
)

router = APIRouter(
    prefix="/permissions",
    tags=["PERMISSION SYSTEM"]
)


@router.post(
    "",
    response_model=PermissionResponse
)
def create_new_permission(
    permission_data: PermissionCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        get_current_user
    )
):

    permission = create_permission(
        db,
        permission_data
    )

    if permission is None:

        raise HTTPException(
            status_code=400,
            detail="Permission already exists"
        )

    return permission


@router.get(
    "",
    response_model=list[PermissionResponse]
)
def get_permissions(
    db: Session = Depends(get_db),
    current_user: User = Depends(
        get_current_user
    )
):

    return get_all_permissions(db)


@router.post(
    "/assign",
    response_model=PermissionAssignResponse
)
def assign_user_permission(
    permission_data: PermissionAssign,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        get_current_user
    )
):

    result = assign_permission(
        db,
        permission_data.username,
        permission_data.permission_name
    )

    if result is None:

        raise HTTPException(
            status_code=404,
            detail="Permission does not exist"
        )

    if result == "EXISTS":

        raise HTTPException(
            status_code=400,
            detail="Permission already assigned"
        )

    return {
        "message": "Permission assigned successfully",
        "username": permission_data.username,
        "permission_name": permission_data.permission_name
    }


@router.get(
    "/my-permissions",
    response_model=MyPermissionResponse
)
def get_my_permissions(
    db: Session = Depends(get_db),
    current_user: User = Depends(
        get_current_user
    )
):

    permissions = get_user_permissions(
        db,
        current_user.username
    )

    return {
        "username": current_user.username,
        "permissions": permissions
    }