from datetime import datetime
from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from forge_api.infrastructure.db.init import db

class AIChatMessageEntity(db.Model):
    __tablename__ = 'ai_chat_messages'

    id = Column(Integer, primary_key=True, autoincrement=True)
    game_id = Column(String(50), ForeignKey('games.id'), nullable=False)
    sender = Column(String(20), nullable=False)
    text = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    game = relationship('GameEntity', back_populates='chat_messages')