from sqlalchemy.orm import Session

from models.audit_log import AuditLog


def create_audit_log(
    db: Session,
    username: str,
    action: str
):

    audit_log = AuditLog(
        username=username,
        action=action
    )

    db.add(audit_log)
    db.commit()
    db.refresh(audit_log)

    return audit_log


def get_audit_logs(
    db: Session
):

    return (
        db.query(AuditLog)
        .order_by(
            AuditLog.id.desc()
        )
        .all()
    )