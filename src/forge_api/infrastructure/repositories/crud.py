from sqlalchemy.orm import Session
from models import GameModel

# Equivalente a un Service o Component que ejecuta queries
def get_game_by_id(db: Session, game_id: str):
    # Equivalente a gameRepository.findById(gameId)
    return db.query(GameModel).filter(GameModel.id == game_id).first()

def get_all_games(db: Session, skip: int = 0, limit: int = 100):
    # Equivalente a gameRepository.findAll()
    return db.query(GameModel).offset(skip).limit(limit).all()