# app/api/v1/deps.py
from typing import Annotated
from fastapi import Depends
from sqlalchemy.orm import Session
from app.core.session import get_db

# 1. Creamos un alias tipado reutilizable para la sesión de BD.
# Esto reduce código repetitivo en tus rutas y ayuda al autocompletado de Pylance.
SessionDep = Annotated[Session, Depends(get_db)]

# Aquí añadirás en el futuro dependencias de seguridad, por ejemplo:
# TokenDep = Annotated[str, Depends(oauth2_scheme)]
# CurrentUserDep = Annotated[User, Depends(get_current_user)]
