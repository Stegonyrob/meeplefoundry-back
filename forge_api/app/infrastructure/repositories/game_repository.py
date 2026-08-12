# app/domain/repositories/game_repository.py
from abc import ABC, abstractmethod
from app.domain.entities.game import Game

class IGameRepository(ABC):
    @abstractmethod
    def save(self, game: Game) -> Game:
        """
        Guarda o actualiza un juego en el sistema de persistencia.
        """
        pass

    @abstractmethod
    def get_by_id(self, game_id: int) -> Game | None:
        """
        Recupera un juego por su ID único. Devuelve None si no existe.
        """
        pass
