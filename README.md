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
### Execution result

Both **Ruff lint** and **pytest** completed successfully in GitHub Actions.

### Assumptions and limitations

The unit tests use synthetic CSV records created in temporary test directories. The original `data/practice-data.csv` remains unchanged. This is a learning exercise and does not connect to production systems.

---

# Swynex DevOps Internship — Task 03

## Containerize Demo Using Docker

### Objective

Containerize the CSV validation application using Docker so that it can run consistently in an isolated environment.

### Tools used

- Docker Desktop
- Docker Compose
- Python
- GitHub

### Key implementation

- Created a Dockerfile to build the application image.
- Used Docker Compose to build and run the validator.
- Configured the container to run as a non-root user (`appuser`).
- Mounted input and output directories for data processing.
- Added error handling for missing and invalid input files.

### Execution results

- Docker image built successfully.
- Docker Compose application ran successfully.
- Validation completed successfully for 24 records.
- Non-root user verification returned `appuser`.
- Missing-file and invalid-data scenarios were tested.

### Limitations

This is a local containerization exercise using synthetic CSV data. It does not deploy the application to a cloud platform or production environment.

---

# Swynex DevOps Internship — Task 04

## Validate Deployment and Rollback

### Objective

Simulate an application deployment, validate deployment-related data, handle a failed deployment, and demonstrate rollback to the previous working version.

### Tools used

- Python
- CSV
- PowerShell
- JSON
- GitHub

### Project structure

- `Task-04-Validate-Deployment-and-Rollback/data/` — original practice data and synthetic invalid test data.
- `Task-04-Validate-Deployment-and-Rollback/app/` — sample application.
- `Task-04-Validate-Deployment-and-Rollback/scripts/` — validation, deployment, and rollback scripts.
- `Task-04-Validate-Deployment-and-Rollback/deployments/` — deployment state information.
- `Task-04-Validate-Deployment-and-Rollback/logs/` — deployment and rollback logs.
- `Task-04-Validate-Deployment-and-Rollback/evidence/` — validation results and screenshots.

### Validation checks

The Python validation script checks:

- Required CSV columns.
- Missing or empty input files.
- Unique and non-empty run IDs.
- Allowed stage and status values.
- Whole-number, non-negative duration.
- Non-empty version values.

### Test cases

| Test ID | Test case | Expected result | Outcome |
|---|---|---|---|
| T01 | Normal input | 24 records accepted | PASS |
| T02 | Missing input file | Validation rejected | PASS |
| T03 | Invalid stage | Invalid record rejected at row 2 | PASS |

### Deployment and rollback workflow

1. Deploy Version 1 successfully.
2. Simulate a Version 2 deployment failure.
3. Keep the previous working version active.
4. Execute the rollback script.
5. Restore Version 1.
6. Verify the deployment state using `deployment_state.json`.
7. Check deployment and rollback logs.
### Execution results

- Version 1 deployed successfully.
- Version 2 deployment failure was simulated.
- The previous working version remained active after the failure.
- Rollback successfully restored Version 1.
- The final deployment state confirmed Version 1 as active.
- Deployment and rollback logs were generated and checked.

### Assumptions and limitations

This task uses a simulated deployment environment and synthetic data. It does not deploy to a production server or cloud platform.
