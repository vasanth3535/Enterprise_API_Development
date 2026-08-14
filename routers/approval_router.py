from fastapi import (
    APIRouter,
    Depends,
    HTTPException
)

from sqlalchemy.orm import Session

from database.database import get_db

from dependencies.auth import get_current_user

from models.user import User

from schemas.approval import (
    ApprovalCreate,
    ApprovalAction,
    ApprovalResponse
)

from services.approval_service import (
    create_approval,
    get_approvals,
    get_approval,
    approve_request,
    reject_request
)

from models.customer import Customer


router = APIRouter(
    prefix="/approvals",
    tags=["Approval Workflow"]
)


@router.post(
    "",
    response_model=ApprovalResponse,
    status_code=201
)
def create_approval_api(
    approval_data: ApprovalCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    customer = (
        db.query(Customer)
        .filter(
            Customer.id == approval_data.customer_id
        )
        .first()
    )

    if customer is None:

        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    if approval_data.approval_level not in [1, 2, 3]:

        raise HTTPException(
            status_code=400,
            detail="Approval level must be 1, 2, or 3"
        )

    approval = create_approval(
        db,
        approval_data.customer_id,
        current_user.username,
        approval_data.approval_level
    )

    return approval


@router.get(
    "",
    response_model=list[ApprovalResponse]
)
def get_all_approvals(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    return get_approvals(db)



@router.get(
    "/{approval_id}",
    response_model=ApprovalResponse
)
def get_one_approval(
    approval_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    approval = get_approval(
        db,
        approval_id
    )

    if approval is None:

        raise HTTPException(
            status_code=404,
            detail="Approval request not found"
        )

    return approval


@router.put(
    "/{approval_id}/approve",
    response_model=ApprovalResponse
)
def approve_approval(
    approval_id: int,
    action_data: ApprovalAction,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    approval = get_approval(
        db,
        approval_id
    )

    if approval is None:

        raise HTTPException(
            status_code=404,
            detail="Approval request not found"
        )

    if approval.status != "PENDING":

        raise HTTPException(
            status_code=400,
            detail="Approval request has already been processed"
        )

    approval = approve_request(
        db,
        approval,
        current_user.username,
        action_data.comments
    )

    return approval



@router.put(
    "/{approval_id}/reject",
    response_model=ApprovalResponse
)
def reject_approval(
    approval_id: int,
    action_data: ApprovalAction,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    approval = get_approval(
        db,
        approval_id
    )

    if approval is None:

        raise HTTPException(
            status_code=404,
            detail="Approval request not found"
        )

    if approval.status != "PENDING":

        raise HTTPException(
            status_code=400,
            detail="Approval request has already been processed"
        )

    approval = reject_request(
        db,
        approval,
        current_user.username,
        action_data.comments
    )

    return approval