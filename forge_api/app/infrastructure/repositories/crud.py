from sqlalchemy.orm import Session
from forge_api.domain.entities import models

def get_game_by_id(db: Session, game_id: str):
    return db.query(models.GameModel).filter(models.GameModel.id == game_id).first()

def get_all_games(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.GameModel).offset(skip).limit(limit).all()