# Swynex DevOps Internship — Task 01
## Set Up Repository Workflow

### Objective
Create a simple repository workflow in which project files are stored in GitHub, changes are made on a feature branch, and GitHub Actions automatically validates a sample CSV file.

### Project structure
- `data/` — input practice data and its data dictionary
- `scripts/` — Python validation script
- `output/` — validated CSV output
- `evidence/` — test inputs, run logs, and validation results
- `.github/workflows/` — GitHub Actions CI workflow

### Requirements
- Python 3.9 or later
- GitHub account and a GitHub repository

### Run locally
From the repository root, run:

```bash
python scripts/validate.py data/practice-data.csv output/validated-practice-data.csv
```

Expected result: `Validation passed: 24 records checked.`

### Validation rules
The script checks required columns, non-empty values, unique `run_id`, allowed stage/status values, and a whole-number non-negative duration.

### Assumptions
The supplied data dictionary describes fields and examples but does not fully define allowed values. For this practice task, the allowed stages are assumed to be `received`, `processing`, `shipped`, and `complete`; statuses are assumed to be `pending`, `open`, and `closed`. These assumptions are documented so a reviewer can reproduce the checks.

### Repository workflow
1. `main` contains the stable version.
2. Create a feature branch for changes.
3. Commit changes to the feature branch.
4. Open a Pull Request targeting `main`.
5. GitHub Actions runs the CSV validation.
6. Review the result and merge only when checks pass.

### Limitations
This is a learning exercise using synthetic data. It does not connect to production systems or use credentials. The CI workflow validates the sample input file; it does not deploy an application.

---

# Swynex DevOps Internship — Task 02
## Build CI Tests

### Objective
Add automated linting and unit tests to check Python code quality and verify the CSV validation script.

### Tools used
- Python 3.11
- pytest — unit testing
- Ruff — Python linting
- GitHub Actions — CI automation

### Files added
- `tests/test_validate.py` — contains three automated test cases.
- `pyproject.toml` — Ruff lint configuration.
- `.github/workflows/ci-tests.yml` — CI workflow for linting and testing.
- `evidence/ci-validation-results.csv` — records expected and observed test results.

### Test cases

| Test ID | Test case | Expected result | Outcome |
|---|---|---|---|
| T01 | Normal input | Accepted | PASS |
| T02 | Empty required field | Rejected | PASS |
| T03 | Negative duration | Rejected | PASS |

### CI workflow
1. GitHub Actions checks out the repository.
2. Python 3.11 is configured.
3. pytest and Ruff are installed.
4. Ruff checks the Python code.
5. pytest runs the automated tests.
6. The workflow reports success or failure.


---

---

## Task 03 – Containerize Demo

### Objective
Containerize a Python-based CSV validation application using Docker. The application validates delivery pipeline records and generates a validated output CSV file.

### Project Structure
All Task 03 files are maintained in a separate folder:

`Task-03-Containerize-Demo/`

- `data/` – Input CSV and data dictionary.
- `scripts/` – Python validation script.
- `output/` – Validated CSV output.
- `evidence/` – Screenshots and validation test results.
- `Dockerfile` – Docker image configuration.
- `docker-compose.yml` – Container execution and environment configuration.
- `.env.example` – Environment variable template.
- `.dockerignore` – Files excluded from the Docker build context.

### Docker Implementation
- Built a Docker image using Python 3.12 Slim.
- Created a non-root user named `appuser`.
- Configured input and output paths using environment variables.
- Used Docker Compose to build and run the application.
- Mounted the output folder to save the generated CSV locally.

### Validation Tests

| Test | Description | Result |
|---|---|---|
| T01 | Normal input with 24 records | PASS |
| T02 | Missing input file | PASS |
| T03 | Invalid stage values | PASS |

### Execution Instructions

Build the Docker image:

`docker compose build`

Run the validation application:

`docker compose run --rm validator`

Check the container user:

`docker compose run --rm validator whoami`

Expected user: `appuser`

### Output
The validated records are generated at:

`output/validated-practice-data.csv`

### Evidence
Screenshots and test results are available in the `evidence/` folder.

### Assumptions and Limitations
- The dataset contains synthetic practice records.
- Allowed stages: `received`, `processing`, `shipped`, `complete`.
- Allowed statuses: `pending`, `open`, `closed`.
- Duration must be a non-negative integer.
- This project is intended for local demonstration and learning, not production deployment.
