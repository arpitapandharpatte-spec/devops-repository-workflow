import csv
import sys
from pathlib import Path

REQUIRED = ["run_id", "stage", "status", "duration_seconds", "version"]
ALLOWED_STAGES = {"received", "processing", "shipped", "complete"}
ALLOWED_STATUSES = {"pending", "open", "closed"}

def validate(input_file, output_file):
    source = Path(input_file)
    destination = Path(output_file)

    if not source.exists() or source.stat().st_size == 0:
        raise ValueError("Input file is missing or empty.")

    with source.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames is None or any(name not in reader.fieldnames for name in REQUIRED):
            raise ValueError("Input CSV is missing one or more required columns.")

        records = []
        seen_ids = set()
        for line_number, row in enumerate(reader, start=2):
            for field in REQUIRED:
                if row.get(field) is None or not row[field].strip():
                    raise ValueError(f"Row {line_number}: {field} cannot be empty.")

            run_id = row["run_id"].strip()
            if run_id in seen_ids:
                raise ValueError(f"Row {line_number}: duplicate run_id '{run_id}'.")
            seen_ids.add(run_id)

            if row["stage"].strip() not in ALLOWED_STAGES:
                raise ValueError(f"Row {line_number}: invalid stage.")
            if row["status"].strip() not in ALLOWED_STATUSES:
                raise ValueError(f"Row {line_number}: invalid status.")

            try:
                duration = int(row["duration_seconds"])
            except ValueError:
                raise ValueError(f"Row {line_number}: duration_seconds must be a whole number.")
            if duration < 0:
                raise ValueError(f"Row {line_number}: duration_seconds cannot be negative.")

            records.append({field: row[field].strip() for field in REQUIRED})

    if not records:
        raise ValueError("Input CSV contains headers but no data rows.")

    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=REQUIRED)
        writer.writeheader()
        writer.writerows(records)

    print(f"Validation passed: {len(records)} records checked.")
    print(f"Validated output saved to: {destination}")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python scripts/validate.py INPUT.csv OUTPUT.csv")
        sys.exit(2)
    try:
        validate(sys.argv[1], sys.argv[2])
    except (ValueError, OSError) as error:
        print(f"Validation failed: {error}")
        sys.exit(1)
