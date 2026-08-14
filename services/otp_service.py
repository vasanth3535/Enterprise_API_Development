import random

from datetime import datetime, timedelta

from sqlalchemy.orm import Session

from models.user import User

from models.otp import OTP


def generate_otp():

    return str(
        random.randint(
            100000,
            999999
        )
    )


def create_otp(
    db: Session,
    email: str
):

    user = (
        db.query(User)
        .filter(
            User.email == email
        )
        .first()
    )

    if user is None:

        return None

    otp_value = generate_otp()

    expires_at = (
        datetime.utcnow()
        + timedelta(minutes=5)
    )

    otp_record = OTP(
        email=email,
        otp=otp_value,
        expires_at=expires_at,
        is_used="NO"
    )

    db.add(otp_record)

    db.commit()

    db.refresh(otp_record)

    print(
        "================================"
    )

    print(
        f"OTP for {email}: {otp_value}"
    )

    print(
        "OTP expires in 5 minutes"
    )

    print(
        "================================"
    )

    return otp_record


def verify_otp(
    db: Session,
    email: str,
    otp_value: str
):

    otp_record = (
        db.query(OTP)
        .filter(
            OTP.email == email,
            OTP.otp == otp_value,
            OTP.is_used == "NO"
        )
        .order_by(
            OTP.id.desc()
        )
        .first()
    )

    if otp_record is None:

        return None

    if datetime.utcnow() > otp_record.expires_at:

        return "EXPIRED"

    otp_record.is_used = "YES"

    db.commit()

    user = (
        db.query(User)
        .filter(
            User.email == email
        )
        .first()
    )

    return user