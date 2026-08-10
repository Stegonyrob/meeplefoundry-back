from domain.entities.user import UserEntity
from application.ports.user_repository_port import UserRepositoryPort
from application.schemas.user_schema import UserCreate

class UserService:
    def __init__(self, user_repository: UserRepositoryPort):
        self.user_repository = user_repository

    def create_user(self, dto: UserCreate) -> UserEntity:
        # En el futuro aqui se aplicara el hash seguro de la password
        hashed_password = f"hashed_{dto.password}"
        
        user_entity = UserEntity(
            id=dto.id,
            username=dto.username,
            email=dto.email,
            hashed_password=hashed_password
        )
        return self.user_repository.save(user_entity)