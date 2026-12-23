import csv
import os
import sys
from pathlib import Path

INPUT_FILE = os.getenv("INPUT_FILE", "data/practice-data.csv")
OUTPUT_FILE = os.getenv("OUTPUT_FILE", "output/validated-practice-data.csv")

REQUIRED_FIELDS = [
    "run_id",
    "stage",
    "status",
    "duration_seconds",
    "version"
]

ALLOWED_STAGES = {"received", "processing", "shipped", "complete"}
ALLOWED_STATUSES = {"pending", "open", "closed"}


def validate():
    input_path = Path(INPUT_FILE)
    output_path = Path(OUTPUT_FILE)

    if not input_path.exists() or input_path.stat().st_size == 0:
        print("ERROR: Input file is missing or empty.")
        return 1

    try:
        with input_path.open("r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            if reader.fieldnames != REQUIRED_FIELDS:
                print("ERROR: CSV headers are missing or invalid.")
                return 1

            rows = list(reader)

        if not rows:
            print("ERROR: Input CSV contains no records.")
            return 1

        errors = []

        for line_number, row in enumerate(rows, start=2):
            if not row["run_id"].strip():
                errors.append(f"Row {line_number}: run_id is missing.")

            if row["stage"] not in ALLOWED_STAGES:
                errors.append(f"Row {line_number}: invalid stage.")

            if row["status"] not in ALLOWED_STATUSES:
                errors.append(f"Row {line_number}: invalid status.")

            try:
                duration = int(row["duration_seconds"])
                if duration < 0:
                    errors.append(f"Row {line_number}: duration cannot be negative.")
            except ValueError:
                errors.append(f"Row {line_number}: duration must be numeric.")

            if not row["version"].strip():
                errors.append(f"Row {line_number}: version is missing.")

        if errors:
            for error in errors:
                print(error)
            print(f"Validation failed: {len(errors)} error(s).")
            return 1

        output_path.parent.mkdir(parents=True, exist_ok=True)

        with output_path.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=REQUIRED_FIELDS)
            writer.writeheader()
            writer.writerows(rows)

        print(f"Validation successful: {len(rows)} records.")
        print(f"Output saved to: {output_path}")
        return 0

    except (OSError, csv.Error) as error:
        print(f"ERROR: {error}")
        return 1


if __name__ == "__main__":
    sys.exit(validate())
