
MITRE_TECHNIQUES = {
    "BRUTE_FORCE": {
        "technique_id": "T1110",
        "technique_name": "Brute Force",
        "tactic": "Credential Access",
        "description": (
            "Repeated attempts to guess or obtain valid credentials."
        ),
        "reference": "https://attack.mitre.org/techniques/T1110/"
    }
}


def map_detection_to_mitre(severity: str) -> dict | None:
    if severity in ["HIGH", "CRITICAL"]:
        return MITRE_TECHNIQUES["BRUTE_FORCE"]

    return None
