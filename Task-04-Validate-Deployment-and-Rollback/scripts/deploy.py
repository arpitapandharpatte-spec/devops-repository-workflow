
import json
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent.parent
DEPLOYMENTS = BASE_DIR / "deployments"
LOGS = BASE_DIR / "logs"

STATE_FILE = DEPLOYMENTS / "deployment_state.json"
LOG_FILE = LOGS / "deployment.log"


def log(message):
    LOGS.mkdir(parents=True, exist_ok=True)
    with LOG_FILE.open("a", encoding="utf-8") as file:
        file.write(f"{datetime.now().isoformat()} - {message}\n")
    print(message)


def deploy(version):
    DEPLOYMENTS.mkdir(parents=True, exist_ok=True)

    previous = None
    if STATE_FILE.exists():
        previous = json.loads(STATE_FILE.read_text())["active_version"]

    if previous:
        state = {
            "active_version": previous,
            "previous_version": previous
        }
        STATE_FILE.write_text(json.dumps(state, indent=4))

    log(f"Starting deployment of {version}")

    if version == "Version 2":
        log("ERROR: Synthetic deployment failure detected.")
        log("Deployment failed. Previous version remains active.")
        return False

    state = {
        "active_version": version,
        "previous_version": previous
    }

    STATE_FILE.write_text(json.dumps(state, indent=4))
    log(f"SUCCESS: {version} deployed successfully.")
    return True


if __name__ == "__main__":
    deploy("Version 1")
