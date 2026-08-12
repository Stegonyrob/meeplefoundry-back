# app/infrastructure/models.py
from sqlalchemy import Column, Integer, String, Float
from app.core.database import Base

class GameORM(Base):
    __tablename__ = "games"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String, nullable=False)
    folder_name = Column(String, nullable=False)
    base_directory = Column(String, nullable=False)
    scale = Column(Float, nullable=False)
    user_id = Column(Integer, nullable=False, index=True)
