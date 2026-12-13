import csv

from app.services.detection import analyze_login_event


def analyze_log_file(file_path: str) -> list[dict]:
    results = []

    with open(file_path, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        required_columns = {
            "username",
            "source_ip",
            "failed_attempts"
        }

        if not required_columns.issubset(reader.fieldnames or []):
            raise ValueError("Invalid CSV columns")

        for row in reader:
            result = analyze_login_event(
                int(row["failed_attempts"])
            )

            results.append({
                "username": row["username"],
                "source_ip": row["source_ip"],
                **result
            })

    return results
