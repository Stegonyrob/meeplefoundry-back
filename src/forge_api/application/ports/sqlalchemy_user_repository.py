from sqlalchemy.orm import Session
from typing import Optional
from domain.entities.user import UserEntity
from application.ports.user_repository_port import UserRepositoryPort

class SqlAlchemyUserRepository(UserRepositoryPort):
    def __init__(self, db_session: Session):
        self.db_session = db_session

    def get_by_id(self, user_id: str) -> Optional[UserEntity]:
        return self.db_session.query(UserEntity).filter(UserEntity.id == user_id).first()

    def get_by_username(self, username: str) -> Optional[UserEntity]:
        return self.db_session.query(UserEntity).filter(UserEntity.username == username).first()

    def save(self, user: UserEntity) -> UserEntity:
        self.db_session.add(user)
        self.db_session.commit()
        self.db_session.refresh(user)
        return user