
import json
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent.parent
DEPLOYMENTS = BASE_DIR / "deployments"
LOGS = BASE_DIR / "logs"

STATE_FILE = DEPLOYMENTS / "deployment_state.json"
LOG_FILE = LOGS / "rollback.log"


def log(message):
    LOGS.mkdir(parents=True, exist_ok=True)
    with LOG_FILE.open("a", encoding="utf-8") as file:
        file.write(f"{datetime.now().isoformat()} - {message}\n")
    print(message)


def rollback():
    if not STATE_FILE.exists():
        log("ERROR: No deployment state found.")
        return False

    state = json.loads(STATE_FILE.read_text(encoding="utf-8"))

    previous = state.get("previous_version")

    if not previous:
        log("ERROR: No previous version available for rollback.")
        return False

    state["active_version"] = previous
    state["previous_version"] = None

    STATE_FILE.write_text(json.dumps(state, indent=4), encoding="utf-8")

    log(f"ROLLBACK SUCCESS: Restored {previous}.")
    log(f"Active deployment: {state['active_version']}")

    return True


if __name__ == "__main__":
    rollback()
