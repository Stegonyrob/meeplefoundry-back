from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from forge_api.infrastructure.config import settings

# La URL de conexion se obtiene dinamicamente desde las variables de entorno
engine = create_engine(
    settings.database_url, connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    """
    Equivalente al EntityManager / Transactional de Spring.
    Abre una sesion por peticion y se asegura de cerrarla al finalizar.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()