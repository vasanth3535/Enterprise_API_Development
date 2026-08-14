from sqlalchemy.orm import Session

from models.user import User

from schemas.auth import UserRegister

from utils.security import (
    hash_password,
    verify_password
)


def create_user(
    db: Session,
    user_data: UserRegister
):

    existing_username = (
        db.query(User)
        .filter(
            User.username == user_data.username
        )
        .first()
    )

    if existing_username:

        return None

    existing_email = (
        db.query(User)
        .filter(
            User.email == user_data.email
        )
        .first()
    )

    if existing_email:

        return None

    new_user = User(
        username=user_data.username,
        email=user_data.email,
        password=hash_password(
            user_data.password
        ),
        role=user_data.role,
        is_active="YES"
    )

    db.add(new_user)

    db.commit()

    db.refresh(new_user)

    return new_user


def authenticate_user(
    db: Session,
    username: str,
    password: str
):

    user = (
        db.query(User)
        .filter(
            User.username == username
        )
        .first()
    )

    if user is None:

        return None

    if not verify_password(
        password,
        user.password
    ):

        return None

    if user.is_active != "YES":

        return None

    return user