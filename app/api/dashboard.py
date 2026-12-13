from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.core.database import get_db
from app.models.incident import Incident

router = APIRouter(prefix="/api/v1/dashboard", tags=["SOC Dashboard"])


@router.get("/stats")
def dashboard_stats(db: Session = Depends(get_db)):
    total = db.query(func.count(Incident.id)).scalar() or 0

    open_incidents = db.query(func.count(Incident.id)).filter(
        Incident.status == "OPEN"
    ).scalar() or 0

    critical = db.query(func.count(Incident.id)).filter(
        Incident.severity == "CRITICAL"
    ).scalar() or 0

    high = db.query(func.count(Incident.id)).filter(
        Incident.severity == "HIGH"
    ).scalar() or 0

    average_risk = db.query(func.avg(Incident.risk_score)).scalar() or 0

    return {
        "total_incidents": total,
        "open_incidents": open_incidents,
        "critical_incidents": critical,
        "high_incidents": high,
        "average_risk_score": round(average_risk, 2)
    }
