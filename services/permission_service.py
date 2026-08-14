from sqlalchemy.orm import Session

from models.permission import (
    Permission,
    UserPermission
)



def create_permission(
    db: Session,
    permission_data
):

    existing_permission = (
        db.query(Permission)
        .filter(
            Permission.name ==
            permission_data.name
        )
        .first()
    )

    if existing_permission:

        return None

    permission = Permission(
        name=permission_data.name,
        description=permission_data.description
    )

    db.add(permission)

    db.commit()

    db.refresh(permission)

    return permission

def get_all_permissions(
    db: Session
):

    return (
        db.query(Permission)
        .order_by(
            Permission.id
        )
        .all()
    )



def assign_permission(
    db: Session,
    username: str,
    permission_name: str
):

    permission = (
        db.query(Permission)
        .filter(
            Permission.name ==
            permission_name
        )
        .first()
    )

    if permission is None:

        return None

    existing_assignment = (
        db.query(UserPermission)
        .filter(
            UserPermission.username ==
            username,
            UserPermission.permission_name ==
            permission_name
        )
        .first()
    )

    if existing_assignment:

        return "EXISTS"

    user_permission = UserPermission(
        username=username,
        permission_name=permission_name
    )

    db.add(user_permission)

    db.commit()

    db.refresh(user_permission)

    return user_permission



def get_user_permissions(
    db: Session,
    username: str
):

    records = (
        db.query(UserPermission)
        .filter(
            UserPermission.username ==
            username
        )
        .all()
    )

    return [
        record.permission_name
        for record in records
    ]



def user_has_permission(
    db: Session,
    username: str,
    permission_name: str
):

    permission = (
        db.query(UserPermission)
        .filter(
            UserPermission.username ==
            username,
            UserPermission.permission_name ==
            permission_name
        )
        .first()
    )

    if permission:

        return True

    return False