# app/core/config.py
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    # Definimos las variables obligatorias y sus tipos
    PROJECT_NAME: str = "Forge API"
    API_V1_STR: str = "/api/v1"
    
    DATABASE_URL: str
    SECRET_KEY: str

    # Pydantic buscará automáticamente este archivo en la raíz del proyecto
    model_config = SettingsConfigDict(
        env_file=".env", 
        env_file_encoding="utf-8",
        extra="ignore" # Ignora variables del .env que no declares aquí
    )

# Instanciamos para que sea un objeto global accesible
settings = Settings()
