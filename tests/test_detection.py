from app.services.detection import analyze_login_event


def test_low_risk_login():
    result = analyze_login_event(1)

    assert result["severity"] == "LOW"
    assert result["risk_score"] == 10
    assert result["suspicious"] is False


def test_medium_risk_login():
    result = analyze_login_event(3)

    assert result["severity"] == "MEDIUM"
    assert result["risk_score"] == 50
    assert result["suspicious"] is True


def test_high_risk_login():
    result = analyze_login_event(5)

    assert result["severity"] == "HIGH"
    assert result["risk_score"] == 80


def test_critical_risk_login():
    result = analyze_login_event(10)

    assert result["severity"] == "CRITICAL"
    assert result["risk_score"] == 100
