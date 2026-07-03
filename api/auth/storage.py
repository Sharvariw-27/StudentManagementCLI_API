import json
import hashlib
from pathlib import Path

DATA_FILE = Path(__file__).parent / "users.json"

def load_users():
    if not DATA_FILE.exists():
        return []
    return json.loads(DATA_FILE.read_text(encoding="utf-8"))

def save_users(users):
    DATA_FILE.write_text(json.dumps(users, indent=2, ensure_ascii=False), encoding="utf-8")

def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode("utf-8")).hexdigest()

def create_user(username: str, password: str, email: str):
    users = load_users()
    # check unique username
    for u in users:
        if u["username"] == username:
            return None
    new_id = max((u["id"] for u in users), default=0) + 1
    user = {
        "id": new_id,
        "username": username,
        "password": hash_password(password),
        "email": email,
    }
    users.append(user)
    save_users(users)
    return user

def get_user_by_username(username: str):
    users = load_users()
    for u in users:
        if u["username"] == username:
            return u
    return None