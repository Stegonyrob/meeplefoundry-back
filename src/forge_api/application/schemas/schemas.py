from pydantic import BaseModel
from typing import Optional, List

# Equivalente a un Record de Java para recibir o devolver datos
class GameResponse(BaseModel):
    id: str
    name: str
    folder_name: str
    scale: float
    status: str

    class Config:
        from_attributes = True # Equivalente a mapear desde la entidad de BD automáticamente (como MapStruct)