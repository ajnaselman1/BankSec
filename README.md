
# BankSec – Banking Security Operations Platform

A Python-based Security Operations Center (SOC) simulation designed to demonstrate authentication threat detection, risk assessment, incident management, log analysis, and security audit logging in a banking environment.

## Project Overview

BankSec is an educational cybersecurity portfolio project that simulates selected security monitoring and incident response workflows relevant to banking environments.

It provides a REST API and a visual SOC dashboard for analyzing suspicious login activity, processing authentication logs, tracking security incidents, and monitoring operational metrics.

All data used in this project is synthetic.

## Key Features

- **Authentication Threat Detection** – identifies suspicious login activity based on failed authentication attempts.
- **Risk Scoring** – assigns risk scores and severity levels: LOW, MEDIUM, HIGH, and CRITICAL.
- **Incident Management** – automatically creates incidents for high-risk and critical events.
- **Incident Lifecycle** – supports OPEN, IN_PROGRESS, and RESOLVED statuses.
- **Audit Logging** – records incident creation and status changes.
- **CSV Log Ingestion** – imports and analyzes synthetic authentication logs.
- **MITRE ATT&CK Mapping** – maps brute-force detections to technique T1110.
- **SOC Dashboard** – displays incident statistics, severity distribution, risk scores, and audit activity.
- **Incident Filtering** – filters incidents by severity and status.
- **REST API** – provides security analysis and incident management endpoints.
- **Automated Testing** – includes unit and API tests using pytest.
- **SQLite Database** – persists incident and audit records.

## Technology Stack

- Python
- FastAPI
- SQLAlchemy
- SQLite
- Streamlit
- Pandas
- Pydantic
- Pytest
- Git

## Architecture

```text
                 +----------------------+
                 |     SOC Analyst      |
                 +----------+-----------+
                            |
                            v
                 +----------------------+
                 |  Streamlit Dashboard |
                 +----------+-----------+
                            |
                            v
                 +----------------------+
                 |     FastAPI REST     |
                 +----------+-----------+
                            |
              +-------------+-------------+
              |             |             |
              v             v             v
          Detection     Incident       Audit
           Engine      Management     Logging
              |
              v
        MITRE ATT&CK
          Mapping
              |
              v
        SQLite Database
```

## Risk Classification

| Failed Login Attempts | Severity | Risk Score |
|---|---|---:|
| 0–2 | LOW | 10 |
| 3–4 | MEDIUM | 50 |
| 5–9 | HIGH | 80 |
| 10+ | CRITICAL | 100 |

High-risk and critical events automatically generate security incidents.

## MITRE ATT&CK Integration

The platform maps high-risk and critical brute-force detections to:

- Technique ID: T1110
- Technique: Brute Force
- Tactic: Credential Access

Reference: https://attack.mitre.org/techniques/T1110/

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API home |
| GET | `/health` | API health check |
| POST | `/api/v1/analyze-login` | Analyze login activity |
| GET | `/api/v1/incidents` | List incidents |
| PATCH | `/api/v1/incidents/{id}/status` | Update incident status |
| GET | `/api/v1/audit` | Retrieve audit logs |
| GET | `/api/v1/dashboard/stats` | Retrieve SOC statistics |
| POST | `/api/v1/logs/analyze` | Analyze imported CSV logs |

Interactive API documentation is available at `/docs`.

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd BankSec
```

Create a virtual environment:

```bash
python -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Application

Start the FastAPI backend:

```bash
uvicorn app.main:app --reload
```

Start the Streamlit dashboard in a second terminal:

```bash
streamlit run dashboard.py
```

Open:

- Dashboard: http://localhost:8501
- API documentation: http://localhost:8000/docs
- Health check: http://localhost:8000/health

## CSV Log Analysis

The project includes synthetic authentication logs in:

`data/auth_logs.csv`

Analyze the imported logs through:

```bash
curl -X POST http://127.0.0.1:8000/api/v1/logs/analyze
```

The API returns the number of processed logs, created incidents, and individual analysis results.

## Running Tests

Run the automated test suite:

```bash
pytest -v
```

## Project Structure

```text
BankSec/
├── app/
│   ├── api/
│   │   └── dashboard.py
│   ├── core/
│   │   └── database.py
│   ├── models/
│   │   ├── audit.py
│   │   ├── incident.py
│   │   └── schemas.py
│   ├── services/
│   │   ├── audit_logger.py
│   │   ├── detection.py
│   │   ├── incident_manager.py
│   │   ├── log_ingestion.py
│   │   └── mitre_mapper.py
│   └── main.py
├── data/
│   └── auth_logs.csv
├── tests/
│   ├── test_api.py
│   ├── test_detection.py
│   └── test_log_ingestion.py
├── dashboard.py
├── pytest.ini
├── requirements.txt
├── .gitignore
└── README.md
```

## Security and Scope

BankSec is an educational portfolio simulation. It uses synthetic data and simplified detection rules.

It is not a production banking system, does not connect to real banking infrastructure, and does not implement enterprise authentication or authorization.

## Future Improvements

- Authentication and role-based access control
- Expanded detection rules
- Docker deployment
- CI/CD integration
- Additional security monitoring capabilities

## Author

Ajna Selman
