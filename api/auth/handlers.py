import datetime
from jose import jwt, JWTError

from auth.storage import create_user, get_user_by_username, hash_password

SECRET_KEY = "change_this_to_a_secure_random_string"
ALGORITHM = "HS256"

def register_user(username: str, password: str, email: str):
    user = create_user(username, password, email)
    if user is None:
        return None  # username already exists
    return user

def login_user(username: str, password: str):
    user = get_user_by_username(username)
    if user is None:
        return None
    if user["password"] != hash_password(password):
        return None
    # create JWT
    expire = datetime.datetime.utcnow() + datetime.timedelta(hours=24)
    token = jwt.encode(
        {
            "sub": user["username"],
            "id": user["id"],
            "exp": expire,
        },
        SECRET_KEY,
        algorithm=ALGORITHM,
    )
    return {"token": token}

def get_current_user_from_token(token: str):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return {"username": payload["sub"], "id": payload["id"]}
    except JWTError:
        return None