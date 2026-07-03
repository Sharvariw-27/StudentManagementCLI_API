from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional

from users.handlers import (
    get_all_users,
    get_user_by_id,
    create_user,
    update_user,
    delete_user,
)

users_router = APIRouter()

# Pydantic models
class UserCreate(BaseModel):
    name: str
    email: str
    age: int

class UserUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    age: Optional[int] = None

@users_router.get("/users", response_model=list)
def list_users():
    return get_all_users()

@users_router.get("/users/{user_id}", response_model=dict)
def get_user(user_id: int):
    user = get_user_by_id(user_id)
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@users_router.post("/users", response_model=dict)
def create_user_route(user: UserCreate):
    return create_user(user.name, user.email, user.age)

@users_router.put("/users/{user_id}", response_model=dict)
def update_user_route(user_id: int, user: UserUpdate):
    updated = update_user(
        user_id,
        name=user.name,
        email=user.email,
        age=user.age,
    )
    if updated is None:
        raise HTTPException(status_code=404, detail="User not found")
    return updated

@users_router.delete("/users/{user_id}")
def delete_user_route(user_id: int):
    if not delete_user(user_id):
        raise HTTPException(status_code=404, detail="User not found")
    return {"message": "User deleted"}