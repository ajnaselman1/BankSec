def analyze_login_event(failed_attempts: int) -> dict:
    reasons = []

    if failed_attempts >= 10:
        severity = "CRITICAL"
        risk_score = 100
        reasons.append("Extremely high number of failed login attempts")

    elif failed_attempts >= 5:
        severity = "HIGH"
        risk_score = 80
        reasons.append("Multiple failed login attempts detected")

    elif failed_attempts >= 3:
        severity = "MEDIUM"
        risk_score = 50
        reasons.append("Repeated failed login attempts")

    else:
        severity = "LOW"
        risk_score = 10
        reasons.append("No significant suspicious activity detected")

    return {
        "failed_attempts": failed_attempts,
        "severity": severity,
        "risk_score": risk_score,
        "suspicious": failed_attempts >= 3,
        "reasons": reasons
    }
