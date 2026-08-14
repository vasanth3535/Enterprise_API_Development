from datetime import datetime

from sqlalchemy.orm import Session

from models.token_blacklist import TokenBlacklist


def is_token_blacklisted(
    db: Session,
    token: str
):

    token_record = (
        db.query(TokenBlacklist)
        .filter(
            TokenBlacklist.token == token
        )
        .first()
    )

    if token_record:

        return True

    return False


def blacklist_token(
    db: Session,
    token: str,
    username: str
):

    existing_token = (
        db.query(TokenBlacklist)
        .filter(
            TokenBlacklist.token == token
        )
        .first()
    )

    if existing_token:

        return existing_token

    blacklist_record = TokenBlacklist(
        token=token,
        username=username,
        blacklisted_at=datetime.utcnow()
    )

    db.add(blacklist_record)

    db.commit()

    db.refresh(blacklist_record)

    return blacklist_record