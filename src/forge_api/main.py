from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Importamos el router que creamos en api/routes/game_router.py
from forge_api.api.routes.game_router import router as game_router

# Inicializamos la aplicación principal (equivalente a tu @SpringBootApplication)
app = FastAPI(title="MeepleFoundry Forge API", version="1.0.0")

# 1. Configuración de CORS (Para permitir que tu marketplace u otros dominios consuman la API)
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

# 2. Registro de Routers (Equivalente a que Spring Boot detecte tus @RestController)
app.include_router(game_router)

# Si mañana creas el router de Blender o de Inventario, solo añades más líneas aquí:
# from api.routes.blender_router import router as blender_router
# app.include_router(blender_router)