import json
import csv
import datetime
import os

def save_reports(rates: dict):
    if not rates:
        return

    os.makedirs("reports", exist_ok=True)
    today = str(datetime.date.today())

    # JSON
    with open("reports/report.json", "w", encoding="utf-8") as f:
        json.dump(
            {"date": today, "rates": rates},
            f,
            ensure_ascii=False,
            indent=2
        )

    # CSV
    with open("reports/report.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["date", "currency", "rate"])
        for currency, value in rates.items():
            writer.writerow([today, currency, value])
