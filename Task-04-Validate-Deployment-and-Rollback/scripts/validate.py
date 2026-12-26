
import csv
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DEFAULT_INPUT = BASE_DIR / "data" / "practice-data.csv"

REQUIRED_COLUMNS = [
    "run_id",
    "stage",
    "status",
    "duration_seconds",
    "version"
]

ALLOWED_STAGES = {"received", "processing", "shipped", "complete"}
ALLOWED_STATUSES = {"pending", "open", "closed"}


def validate(input_file):
    path = Path(input_file)

    if not path.exists() or path.stat().st_size == 0:
        raise ValueError("Input file is missing or empty.")

    with path.open("r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        if reader.fieldnames != REQUIRED_COLUMNS:
            raise ValueError("Invalid or missing CSV columns.")

        records = list(reader)

    if not records:
        raise ValueError("CSV contains no records.")

    run_ids = set()

    for row_number, row in enumerate(records, start=2):
        run_id = row["run_id"].strip()

        if not run_id or run_id in run_ids:
            raise ValueError(f"Invalid or duplicate run_id at row {row_number}.")

        run_ids.add(run_id)

        if row["stage"] not in ALLOWED_STAGES:
            raise ValueError(f"Invalid stage at row {row_number}.")

        if row["status"] not in ALLOWED_STATUSES:
            raise ValueError(f"Invalid status at row {row_number}.")

        try:
            duration = int(row["duration_seconds"])
        except ValueError:
            raise ValueError(f"Duration must be a whole number at row {row_number}.")

        if duration < 0:
            raise ValueError(f"Negative duration at row {row_number}.")

        if not row["version"].strip():
            raise ValueError(f"Missing version at row {row_number}.")

    return len(records)


if __name__ == "__main__":
    input_file = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_INPUT

    try:
        count = validate(input_file)
        print(f"Validation passed: {count} records checked.")
    except (ValueError, OSError) as error:
        print(f"Validation failed: {error}")
        sys.exit(1)
