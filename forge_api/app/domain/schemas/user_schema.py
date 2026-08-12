from pydantic import BaseModel, EmailStr
from datetime import datetime

class UserCreate(BaseModel):
    id: str
    username: str
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    id: str
    username: str
    email: EmailStr
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True