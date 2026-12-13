
from fastapi.testclient import TestClient

from app.main import app
from app.services.log_ingestion import analyze_log_file

client = TestClient(app)


def test_csv_log_ingestion():
    results = analyze_log_file("data/auth_logs.csv")

    assert len(results) == 5
    assert results[0]["severity"] == "LOW"
    assert results[2]["severity"] == "CRITICAL"


def test_csv_analysis_endpoint():
    response = client.post("/api/v1/logs/analyze")

    assert response.status_code == 200

    data = response.json()

    assert data["processed_logs"] == 5
    assert data["created_incidents"] == 3
    assert len(data["results"]) == 5
