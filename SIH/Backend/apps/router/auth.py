from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from apps.core.security import get_password_hash, verify_password, create_access_token

router = APIRouter()

# Request models
class RegisterRequest(BaseModel):
    username: str
    password: str

class LoginRequest(BaseModel):
    username: str
    password: str

# In-memory "DB" for now
fake_users_db = {}

@router.post("/register")
def register(request: RegisterRequest):
    if request.username in fake_users_db:
        raise HTTPException(status_code=400, detail="User already exists")
    hashed_pw = get_password_hash(request.password)
    fake_users_db[request.username] = {"username": request.username, "password": hashed_pw}
    return {"msg": "User registered"}

@router.post("/login")
def login(request: LoginRequest):
    user = fake_users_db.get(request.username)
    if not user or not verify_password(request.password, user["password"]):
        raise HTTPException(status_code=401, detail="Invalid username or password")
    token = create_access_token({"sub": request.username})
    return {"access_token": token, "token_type": "bearer"}
