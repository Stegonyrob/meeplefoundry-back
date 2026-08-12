from sqlalchemy.orm import Session
from typing import Optional
from forge_api.domain.entities.user import User
from forge_api.application.ports.user_repository_port import UserRepositoryPort

class SqlAlchemyUserRepository(UserRepositoryPort):
    def __init__(self, db_session: Session):
        self.db_session = db_session

    def get_by_id(self, user_id: str) -> Optional[User]:
        return self.db_session.query(User).filter(User.id == user_id).first()

    def get_by_username(self, username: str) -> Optional[User]:
        return self.db_session.query(User).filter(User.username == username).first()

    def save(self, user: User) -> User:
        self.db_session.add(user)
        self.db_session.commit()
        self.db_session.refresh(user)
        return user