from datetime import datetime
from sqlalchemy import Column, String, Float, DateTime
from sqlalchemy.orm import relationship
from forge_api.infrastructure.db.init import db # O tu archivo de base de datos base

class GameEntity(db.Model):
    __tablename__ = 'games'

    id = Column(String(50), primary_key=True)
    name = Column(String(150), nullable=False)
    folder_name = Column(String(100), nullable=False)
    base_directory = Column(String(255), nullable=False)
    total_assets = Column(Float, default=0)
    scale = Column(Float, default=1.0)
    status = Column(String(30), default='active')
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relaciones JPA-style
    inventory_items = relationship('InventoryItemEntity', back_populates='game', cascade='all, delete-orphan')
    assets = relationship('GalleryAssetEntity', back_populates='game', cascade='all, delete-orphan')
    chat_messages = relationship('AIChatMessageEntity', back_populates='game', cascade='all, delete-orphan')