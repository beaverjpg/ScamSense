import json
import os
from datetime import datetime

HISTORY_FILE = "scan_history.json"


def save_scan(message, result):

    scan_data = {
        "message": message,
        "score": result["score"],
        "risk_level": result["risk_level"],
        "detected_categories": result["detected_categories"],
        "detected_keywords": result["detected_keywords"],
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    if os.path.exists(HISTORY_FILE):

        with open(HISTORY_FILE, "r") as file:
            try:
                history = json.load(file)
            except json.JSONDecodeError:
                history = []

    else:
        history = []

    history.append(scan_data)

    with open(HISTORY_FILE, "w") as file:
        json.dump(history, file, indent=4)


def get_history():

    if not os.path.exists(HISTORY_FILE):
        return []

    with open(HISTORY_FILE, "r") as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            return []