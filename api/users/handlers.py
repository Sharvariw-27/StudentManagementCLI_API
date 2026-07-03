from users.storage import load_users, save_users

def get_all_users():
    return load_users()

def get_user_by_id(user_id: int):
    users = load_users()
    for u in users:
        if u["id"] == user_id:
            return u
    return None

def create_user(name: str, email: str, age: int):
    users = load_users()
    # auto-increment id
    new_id = max((u["id"] for u in users), default=0) + 1
    user = {"id": new_id, "name": name, "email": email, "age": age}
    users.append(user)
    save_users(users)
    return user

def update_user(user_id: int, name: str = None, email: str = None, age: int = None):
    users = load_users()
    for u in users:
        if u["id"] == user_id:
            if name is not None:
                u["name"] = name
            if email is not None:
                u["email"] = email
            if age is not None:
                u["age"] = age
            save_users(users)
            return u
    return None

def delete_user(user_id: int):
    users = load_users()
    for i, u in enumerate(users):
        if u["id"] == user_id:
            users.pop(i)
            save_users(users)
            return True
    return False