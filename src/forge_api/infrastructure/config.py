from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    database_url: str
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    debug_mode: bool = False
    marketplace_url: str

    class Config:
        env_file = ".env"

# Instancia global única que se importa donde se necesite
settings = Settings()