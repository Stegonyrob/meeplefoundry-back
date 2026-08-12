from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class GameCreate(BaseModel):
    id: str
    name: str
    folder_name: str
    base_directory: str
    scale: Optional[float] = 1.0
    user_id: str

class GameResponse(BaseModel):
    id: str
    name: str
    folder_name: str
    base_directory: str
    scale: float
    status: str
    user_id: str
    created_at: datetime

    class Config:
        from_attributes = True