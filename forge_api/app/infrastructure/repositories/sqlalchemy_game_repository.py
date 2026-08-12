# app/infrastructure/repositories/sqlalchemy_game_repository.py
from sqlalchemy.orm import Session
from app.domain.repositories.game_repository import IGameRepository
from app.domain.entities.game import Game
from app.infrastructure.models import GameORM

class SqlAlchemyGameRepository(IGameRepository):
    def __init__(self, db: Session):
        """
        Recibe la sesión de SQLAlchemy (Inyectada desde los endpoints).
        """
        self.db = db

    def save(self, game: Game) -> Game:
        # 1. Convertimos la Entidad del Dominio en un modelo del ORM (SQLAlchemy)
        db_game = GameORM(
            id=game.id,
            name=game.name,
            folder_name=game.folder_name,
            base_directory=game.base_directory,
            scale=game.scale,
            user_id=game.user_id
        )
        
        # 2. Operación nativa de base de datos
        self.db.add(db_game)
        self.db.commit()
        self.db.refresh(db_game)
        
        # 3. Mapeamos de vuelta a la Entidad Pura del Dominio para devolverla limpia
        return Game(
            id=db_game.id,
            name=db_game.name,
            folder_name=db_game.folder_name,
            base_directory=db_game.base_directory,
            scale=db_game.scale,
            user_id=db_game.user_id
        )

    def get_by_id(self, game_id: int) -> Game | None:
        db_game = self.db.query(GameORM).filter(GameORM.id == game_id).first()
        if not db_game:
            return None
            
        return Game(
            id=db_game.id,
            name=db_game.name,
            folder_name=db_game.folder_name,
            base_directory=db_game.base_directory,
            scale=db_game.scale,
            user_id=db_game.user_id
        )
