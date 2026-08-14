from sqlalchemy.orm import Session

from models.approval import Approval


def create_approval(
    db: Session,
    customer_id: int,
    username: str,
    approval_level: int
):

    approval = Approval(
        customer_id=customer_id,
        requested_by=username,
        approval_level=approval_level,
        status="PENDING"
    )

    db.add(approval)
    db.commit()
    db.refresh(approval)

    return approval


def get_approvals(
    db: Session
):

    return (
        db.query(Approval)
        .order_by(
            Approval.id.desc()
        )
        .all()
    )


def get_approval(
    db: Session,
    approval_id: int
):

    return (
        db.query(Approval)
        .filter(
            Approval.id == approval_id
        )
        .first()
    )


def approve_request(
    db: Session,
    approval,
    username: str,
    comments: str | None
):

    approval.status = "APPROVED"
    approval.approved_by = username
    approval.comments = comments

    db.commit()
    db.refresh(approval)

    return approval


def reject_request(
    db: Session,
    approval,
    username: str,
    comments: str | None
):

    approval.status = "REJECTED"
    approval.approved_by = username
    approval.comments = comments

    db.commit()
    db.refresh(approval)

    return approval