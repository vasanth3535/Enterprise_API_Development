from sqlalchemy.orm import Session

from models.session import UserSession


def create_session(
    db: Session,
    username: str,
    access_token: str
):

    new_session = UserSession(
        username=username,
        access_token=access_token,
        is_active="YES"
    )

    db.add(new_session)

    db.commit()

    db.refresh(new_session)

    return new_session


def get_active_sessions(
    db: Session,
    username: str
):

    sessions = (
        db.query(UserSession)
        .filter(
            UserSession.username == username,
            UserSession.is_active == "YES"
        )
        .order_by(
            UserSession.created_at.desc()
        )
        .all()
    )

    return sessions


def revoke_session(
    db: Session,
    username: str,
    session_id: int
):

    session = (
        db.query(UserSession)
        .filter(
            UserSession.id == session_id,
            UserSession.username == username,
            UserSession.is_active == "YES"
        )
        .first()
    )

    if session is None:

        return None

    session.is_active = "NO"

    db.commit()

    db.refresh(session)

    return session