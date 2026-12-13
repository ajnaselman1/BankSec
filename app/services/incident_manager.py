from sqlalchemy.orm import Session
from app.models.incident import Incident


def create_incident(
    db: Session,
    username: str,
    source_ip: str,
    severity: str,
    risk_score: int,
    description: str
):
    incident = Incident(
        username=username,
        source_ip=source_ip,
        severity=severity,
        risk_score=risk_score,
        description=description
    )

    db.add(incident)
    db.commit()
    db.refresh(incident)

    return incident


def get_all_incidents(db: Session):
    return (
        db.query(Incident)
        .order_by(Incident.created_at.desc())
        .all()
    )


def get_incident(db: Session, incident_id: int):
    return db.query(Incident).filter(
        Incident.id == incident_id
    ).first()


def update_incident_status(db: Session, incident_id: int, status: str):
    incident = get_incident(db, incident_id)

    if incident:
        incident.status = status
        db.commit()
        db.refresh(incident)

    return incident
