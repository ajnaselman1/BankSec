
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import Base, engine, get_db
from app.models import incident, audit
from app.models.schemas import LoginEvent, LoginAnalysisResult
from app.services.detection import analyze_login_event
from app.services.mitre_mapper import map_detection_to_mitre
from app.services.incident_manager import (
    create_incident,
    get_all_incidents,
    get_incident,
    update_incident_status
)
from app.services.audit_logger import log_activity, get_audit_logs
from app.api.dashboard import router as dashboard_router
from app.services.log_ingestion import analyze_log_file

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="BankSec",
    description="Banking Security Operations Platform",
    version="1.0.0"
)

app.include_router(dashboard_router)


@app.get("/")
def home():
    return {"message": "BankSec API is running"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post(
    "/api/v1/analyze-login",
    response_model=LoginAnalysisResult
)
def analyze_login(
    event: LoginEvent,
    db: Session = Depends(get_db)
):
    result = analyze_login_event(event.failed_attempts)
    mitre_mapping = map_detection_to_mitre(result["severity"])

    if result["suspicious"]:
        create_incident(
            db=db,
            username=event.username,
            source_ip=event.source_ip,
            severity=result["severity"],
            risk_score=result["risk_score"],
            description="Suspicious login activity detected"
        )

        log_activity(
            db=db,
            action="LOGIN_ANALYSIS_INCIDENT_CREATED",
            username=event.username,
            details=f"{result['severity']} risk from {event.source_ip}"
        )

    return {
        "username": event.username,
        "source_ip": event.source_ip,
        **result,
        "mitre_mapping": mitre_mapping
    }


@app.get("/api/v1/incidents")
def list_incidents(db: Session = Depends(get_db)):
    return get_all_incidents(db)


@app.patch("/api/v1/incidents/{incident_id}/status")
def change_incident_status(
    incident_id: int,
    status: str,
    username: str = "soc_analyst",
    db: Session = Depends(get_db)
):
    allowed_statuses = ["OPEN", "IN_PROGRESS", "RESOLVED"]

    if status not in allowed_statuses:
        raise HTTPException(
            status_code=400,
            detail="Invalid incident status"
        )

    incident_record = update_incident_status(
        db,
        incident_id,
        status
    )

    if not incident_record:
        raise HTTPException(
            status_code=404,
            detail="Incident not found"
        )

    log_activity(
        db=db,
        action="INCIDENT_STATUS_UPDATED",
        username=username,
        details=f"Incident {incident_id} status changed to {status}"
    )

    return {
        "message": "Incident status updated",
        "incident_id": incident_id,
        "status": status
    }


@app.get("/api/v1/audit")
def list_audit_logs(db: Session = Depends(get_db)):
    entries = get_audit_logs(db)

    return [
        {
            "id": entry.id,
            "action": entry.action,
            "username": entry.username,
            "details": entry.details,
            "created_at": entry.created_at
        }
        for entry in entries
    ]


@app.post("/api/v1/logs/analyze")
def analyze_logs(db: Session = Depends(get_db)):
    try:
        results = analyze_log_file("data/auth_logs.csv")
    except (ValueError, OSError) as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    created_incidents = 0

    for result in results:
        if result["severity"] in ["HIGH", "CRITICAL"]:
            create_incident(
                db=db,
                username=result["username"],
                source_ip=result["source_ip"],
                severity=result["severity"],
                risk_score=result["risk_score"],
                description=(
                    "Suspicious activity detected from imported CSV logs"
                )
            )

            log_activity(
                db=db,
                action="INCIDENT_CREATED_FROM_CSV",
                username=result["username"],
                details=(
                    f"{result['severity']} risk detected "
                    f"from {result['source_ip']}"
                )
            )

            created_incidents += 1

    return {
        "processed_logs": len(results),
        "created_incidents": created_incidents,
        "results": results
    }
