from datetime import datetime
from sqlalchemy import Column, String, Boolean, DateTime
from sqlalchemy.orm import relationship
from infrastructure.db.init import db

class UserEntity(db.Model):
    __tablename__ = 'users'

    id = Column(String(50), primary_key=True)
    username = Column(String(100), unique=True, nullable=False)
    email = Column(String(150), unique=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relación con los proyectos de juegos de este usuario
    games = relationship('GameEntity', back_populates='user', cascade='all, delete-orphan')