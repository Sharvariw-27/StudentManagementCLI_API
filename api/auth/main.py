from fastapi import APIRouter, HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel

from auth.handlers import register_user, login_user, get_current_user_from_token

auth_router = APIRouter()
security = HTTPBearer()

class RegisterRequest(BaseModel):
    username: str
    password: str
    email: str

class LoginRequest(BaseModel):
    username: str
    password: str

@auth_router.post("/auth/register")
def register(req: RegisterRequest):
    user = register_user(req.username, req.password, req.email)
    if user is None:
        raise HTTPException(status_code=400, detail="Username already exists")
    return {"message": "User registered", "username": user["username"]}

@auth_router.post("/auth/login")
def login(req: LoginRequest):
    result = login_user(req.username, req.password)
    if result is None:
        raise HTTPException(status_code=401, detail="Invalid username or password")
    return result

@auth_router.get("/auth/me")
def me(credentials: HTTPAuthorizationCredentials = Depends(security)):
    token = credentials.credentials
    user = get_current_user_from_token(token)
    if user is None:
        raise HTTPException(status_code=401, detail="Invalid or expired token")
    return user