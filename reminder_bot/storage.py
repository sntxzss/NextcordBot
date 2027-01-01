import json
from pathlib import Path

REMINDERS_FILE = Path(__file__).with_name("reminders.json")


def load_reminders() -> list[dict]:
    if not REMINDERS_FILE.exists():
        return []
    return json.loads(REMINDERS_FILE.read_text(encoding="utf-8"))


def save_reminders(items: list[dict]) -> None:
    REMINDERS_FILE.write_text(
        json.dumps(items, ensure_ascii=False, indent=2), encoding="utf-8")
