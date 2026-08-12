from sqlalchemy import Column, String, Integer, Float, ForeignKey
from sqlalchemy.orm import relationship
from forge_api.infrastructure.db.init import db

class GalleryAssetEntity(db.Model):
    __tablename__ = 'gallery_assets'

    id = Column(String(50), primary_key=True)
    game_id = Column(String(50), ForeignKey('games.id'), nullable=False)
    filename = Column(String(200), nullable=False)
    relative_path = Column(String(255), nullable=False)
    url = Column(String(255), nullable=False)
    title = Column(String(150), nullable=False)
    asset_type = Column(String(30), nullable=False)
    asset_kind = Column(String(30), nullable=False)
    status = Column(String(30), default='ready')
    poly_count = Column(Integer, default=0)
    dimensions = Column(String(50), nullable=True)
    confidence_score = Column(Float, default=1.0)
    stl_path = Column(String(255), nullable=True)

    game = relationship('GameEntity', back_populates='assets')