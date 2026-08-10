from typing import Protocol, Optional
from domain.entities.user import UserEntity

class UserRepositoryPort(Protocol):
    def get_by_id(self, user_id: str) -> Optional[UserEntity]:
        ...
    def get_by_username(self, username: str) -> Optional[UserEntity]:
        ...
    def save(self, user: UserEntity) -> UserEntity:
        ...