# app/api/v1/endpoints/games.py
from fastapi import APIRouter, HTTPException
from app.api.v1.deps import SessionDep
# Puedes importar aquí tus esquemas cuando los tengas listos:
# from app.domain.schemas.game import GameResponse

router = APIRouter()

@router.get("/", summary="Obtener lista de juegos")
def listar_juegos(db: SessionDep):
    """
    Endpoint para probar que la base de datos se inyecta correctamente.
    """
    # Al escribir "db." aquí, Pylance te dará autocompletado total de SQLAlchemy
    # juegos = db.query(TuModeloORM).all()
    
    return {"status": "Conexión inyectada con éxito", "data": []}
