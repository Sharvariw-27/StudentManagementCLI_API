import json
from pathlib import Path

DATA_FILE = Path(__file__).parent / "users.json"

def load_users():
    if not DATA_FILE.exists():
        return []
    return json.loads(DATA_FILE.read_text(encoding="utf-8"))

def save_users(users):
    DATA_FILE.write_text(json.dumps(users, indent=2, ensure_ascii=False), encoding="utf-8")