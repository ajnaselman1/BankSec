from sqlalchemy.orm import Session
from app.models.audit import AuditLog


def log_activity(
    db: Session,
    action: str,
    username: str,
    details: str
):
    entry = AuditLog(
        action=action,
        username=username,
        details=details
    )

    db.add(entry)
    db.commit()
    db.refresh(entry)

    return entry


def get_audit_logs(db: Session):
    return (
        db.query(AuditLog)
        .order_by(AuditLog.created_at.desc())
        .all()
    )
