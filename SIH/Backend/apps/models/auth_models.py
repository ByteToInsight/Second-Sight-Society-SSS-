from pydantic import BaseModel, Field
from typing import Optional

class RegisterRequest(BaseModel):
    username: str
    password: str
    role: str = Field(..., description="user role kept for future use")
    full_name: Optional[str] = None

class LoginRequest(BaseModel):
    username: str
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
