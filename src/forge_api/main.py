from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from codecs import db, GameModel
import crud
import schemas

app = FastAPI(title="BoardGame Backend API", version="1.0.0")

# Dependencia para abrir y cerrar la sesión de base de datos (Equivalente al EntityManager / Transactional)
def get_db():
    session = db.session
    try:
        yield session
    finally:
        session.close()

# Equivalente a @GetMapping("/api/games/{gameId}")
@app.get("/api/games/{game_id}", response_model=schemas.GameResponse)
def read_game(game_id: str, db: Session = Depends(get_db)):
    db_game = crud.get_game_by_id(db, game_id=game_id)
    if db_game is None:
        raise HTTPException(status_code=404, detail="Game project not found")
    return db_game