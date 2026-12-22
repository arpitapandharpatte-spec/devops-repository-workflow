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
