import json
import os

FILE = "data/progress.json"


def _ensure_file():
    """Ensure directory and file exist."""
    os.makedirs(os.path.dirname(FILE), exist_ok=True)
    if not os.path.exists(FILE):
        with open(FILE, "w") as f:
            json.dump([], f)


def save_weak_topic(topic):
    """Save a weak topic (avoid duplicates & clean input)."""
    if not topic or not topic.strip():
        return  # ignore empty input

    topic = topic.strip().lower()

    _ensure_file()

    try:
        with open(FILE, "r") as f:
            data = json.load(f)
    except json.JSONDecodeError:
        data = []

    if topic not in data:
        data.append(topic)

        with open(FILE, "w") as f:
            json.dump(data, f, indent=4)


def get_weak_topics():
    """Retrieve all weak topics."""
    _ensure_file()

    try:
        with open(FILE, "r") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []


def clear_weak_topics():
    """Optional: Clear all stored topics."""
    _ensure_file()
    with open(FILE, "w") as f:
        json.dump([], f, indent=4)