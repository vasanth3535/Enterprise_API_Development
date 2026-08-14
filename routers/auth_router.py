from fastapi import (
    APIRouter,
    Depends,
    HTTPException
)

from fastapi.security import (
    HTTPBearer,
    HTTPAuthorizationCredentials
)

from sqlalchemy.orm import Session

from database.database import get_db

from schemas.auth import (
    UserRegister,
    UserLogin,
    UserResponse,
    TokenResponse,
    OTPRequest,
    OTPVerify
)

from schemas.token_blacklist import (
    LogoutResponse
)

from services.auth_service import (
    create_user,
    authenticate_user
)

from services.otp_service import (
    create_otp,
    verify_otp
)

from services.session_service import (
    create_session
)

from services.token_blacklist_service import (
    blacklist_token
)

from services.audit_log_service import (
    create_audit_log
)

from utils.security import (
    create_access_token
)

from dependencies.auth import (
    get_current_user
)

from models.user import User


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


security = HTTPBearer()



@router.post(
    "/register",
    response_model=UserResponse,
    status_code=201
)
def register(
    user_data: UserRegister,
    db: Session = Depends(get_db)
):

    user = create_user(
        db,
        user_data
    )

    if user is None:

        raise HTTPException(
            status_code=400,
            detail="Username or email already exists"
        )

    return user

@router.post(
    "/login",
    response_model=TokenResponse
)
def login(
    user_data: UserLogin,
    db: Session = Depends(get_db)
):

    user = authenticate_user(
        db,
        user_data.username,
        user_data.password
    )

    if user is None:

        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )

    access_token = create_access_token(
        user.username
    )

    create_session(
        db,
        user.username,
        access_token
    )

    create_audit_log(
        db,
        user.username,
        "LOGIN"
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }


@router.post(
    "/request-otp"
)
def request_otp(
    otp_data: OTPRequest,
    db: Session = Depends(get_db)
):

    otp_record = create_otp(
        db,
        otp_data.email
    )

    if otp_record is None:

        raise HTTPException(
            status_code=404,
            detail="User with this email does not exist"
        )

    return {
        "message": "OTP generated successfully",
        "email": otp_data.email,
        "expires_in": "5 minutes"
    }



@router.post(
    "/verify-otp",
    response_model=TokenResponse
)
def verify_otp_login(
    otp_data: OTPVerify,
    db: Session = Depends(get_db)
):

    result = verify_otp(
        db,
        otp_data.email,
        otp_data.otp
    )

    if result == "EXPIRED":

        raise HTTPException(
            status_code=401,
            detail="OTP has expired"
        )

    if result is None:

        raise HTTPException(
            status_code=401,
            detail="Invalid or already used OTP"
        )

    access_token = create_access_token(
        result.username
    )

    create_session(
        db,
        result.username,
        access_token
    )

    create_audit_log(
        db,
        result.username,
        "LOGIN"
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }



@router.post(
    "/logout",
    response_model=LogoutResponse
)
def logout(
    credentials: HTTPAuthorizationCredentials = Depends(
        security
    ),
    db: Session = Depends(get_db)
):

    token = credentials.credentials

    current_user = get_current_user(
        credentials=credentials,
        db=db
    )

    blacklist_record = blacklist_token(
        db,
        token,
        current_user.username
    )

    create_audit_log(
        db,
        current_user.username,
        "LOGOUT"
    )

    return {
        "message": "Logout successful. JWT token has been blacklisted.",
        "username": current_user.username,
        "blacklisted_at": blacklist_record.blacklisted_at
    }