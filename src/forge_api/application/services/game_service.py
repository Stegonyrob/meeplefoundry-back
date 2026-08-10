from forge_api.domain.entities.game import GameEntity
from forge_api.application.ports.game_repository_port import GameRepositoryPort
from forge_api.application.schemas.game_schema import GameCreate
class GameService:
    def __init__(self, game_repository: GameRepositoryPort):
        self.game_repository = game_repository

    def create_game(self, dto: GameCreate) -> GameEntity:
        game_entity = GameEntity(
            id=dto.id,
            name=dto.name,
            folder_name=dto.folder_name,
            base_directory=dto.base_directory,
            scale=dto.scale,
            user_id=dto.user_id
        )
        return self.game_repository.save(game_entity)