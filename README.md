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
