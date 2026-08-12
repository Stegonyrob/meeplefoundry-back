# app/domain/services/game_service.py
from app.domain.entities.game import Game
from app.domain.schemas.game import GameCreate
from app.domain.repositories.game_repository import IGameRepository

class GameService:
    def __init__(self, game_repository: IGameRepository):
        self.game_repository = game_repository

    def create_game(self, dto: GameCreate) -> Game:
        game_entity = Game(
            id=dto.id,
            name=dto.name,
            folder_name=dto.folder_name,
            base_directory=dto.base_directory,
            scale=dto.scale,
            user_id=dto.user_id
        )
        return self.game_repository.save(game_entity)
