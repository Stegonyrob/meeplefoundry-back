from sqlalchemy import Column, String, Integer, Float, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from infrastructure.db.init import db

class InventoryItemEntity(db.Model):
    __tablename__ = 'inventory_items'

    id = Column(String(50), primary_key=True)
    game_id = Column(String(50), ForeignKey('games.id'), nullable=False)
    name = Column(String(150), nullable=False)
    element_type = Column(String(50), default='custom')
    geometry = Column(String(30), default='rectangular')
    quantity = Column(Integer, default=1)
    unique = Column(Boolean, default=False)
    width_mm = Column(Float, default=0.0)
    length_mm = Column(Float, default=0.0)
    height_mm = Column(Float, default=0.0)
    sleeve_type = Column(String(30), default='none')
    protection_level = Column(String(20), default='normal')

    game = relationship('GameEntity', back_populates='inventory_items')