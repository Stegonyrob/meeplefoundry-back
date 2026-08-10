from sqlalchemy.orm import Session
from typing import List, Optional
from domain.entities.game import GameEntity
from application.ports.game_repository_port import GameRepositoryPort

class SqlAlchemyGameRepository(GameRepositoryPort):
    def __init__(self, db_session: Session):
        self.db_session = db_session

    def get_by_id(self, game_id: str) -> Optional[GameEntity]:
        return self.db_session.query(GameEntity).filter(GameEntity.id == game_id).first()

    def get_all_by_user(self, user_id: str) -> List[GameEntity]:
        return self.db_session.query(GameEntity).filter(GameEntity.user_id == user_id).all()

    def save(self, game: GameEntity) -> GameEntity:
        self.db_session.add(game)
        self.db_session.commit()
        self.db_session.refresh(game)
        return game

    def delete(self, game_id: str) -> bool:
        game = self.get_by_id(game_id)
        if game:
            self.db_session.delete(game)
            self.db_session.commit()
            return True
        return False