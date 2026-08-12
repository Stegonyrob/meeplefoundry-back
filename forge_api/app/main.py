# app/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.v1.router import api_router  # Autocompletado impecable por Pylance
from app.core.config import settings

app = FastAPI(title="MeepleFoundry Forge API", version="1.0.0")

# Configuración de CORS
origins = [
    "https://tu-marketplace-domain.com",
    "http://localhost:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Registro automatizado de todas las rutas de la versión 1
app.include_router(api_router, prefix="/api/v1")
