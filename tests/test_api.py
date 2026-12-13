
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_login_analysis_creates_high_risk_incident():
    response = client.post(
        "/api/v1/analyze-login",
        json={
            "username": "test_soc_user",
            "source_ip": "192.0.2.10",
            "failed_attempts": 7
        }
    )

    assert response.status_code == 200

    data = response.json()
    assert data["severity"] == "HIGH"
    assert data["risk_score"] == 80
    assert data["suspicious"] is True


def test_login_analysis_validates_input():
    response = client.post(
        "/api/v1/analyze-login",
        json={
            "username": "",
            "source_ip": "192.0.2.10",
            "failed_attempts": 7
        }
    )

    assert response.status_code == 422


def test_invalid_incident_status():
    response = client.patch(
        "/api/v1/incidents/1/status",
        params={"status": "INVALID"}
    )

    assert response.status_code == 400


def test_audit_endpoint():
    response = client.get("/api/v1/audit")

    assert response.status_code == 200
    assert isinstance(response.json(), list)
