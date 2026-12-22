
import csv
import pytest
from scripts.validate import validate


def create_csv(path, records):
    fields = [
        "run_id",
        "stage",
        "status",
        "duration_seconds",
        "version",
    ]

    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(records)


def valid_record():
    return {
        "run_id": "RUN-TEST-001",
        "stage": "processing",
        "status": "pending",
        "duration_seconds": "41",
        "version": "Version 1",
    }


def test_normal_input_passes(tmp_path):
    source = tmp_path / "input.csv"
    output = tmp_path / "output.csv"

    create_csv(source, [valid_record()])

    validate(source, output)

    assert output.exists()
    with output.open(encoding="utf-8") as file:
        assert len(list(csv.DictReader(file))) == 1


def test_empty_required_value_fails(tmp_path):
    source = tmp_path / "input.csv"
    output = tmp_path / "output.csv"

    record = valid_record()
    record["run_id"] = ""
    create_csv(source, [record])

    with pytest.raises(ValueError, match="cannot be empty"):
        validate(source, output)


def test_negative_duration_fails(tmp_path):
    source = tmp_path / "input.csv"
    output = tmp_path / "output.csv"

    record = valid_record()
    record["duration_seconds"] = "-5"
    create_csv(source, [record])

    with pytest.raises(ValueError, match="cannot be negative"):
        validate(source, output)
