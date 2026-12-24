"""
In-memory game store for Tic-Tac-Toe REST API.

Simple dictionary-based store with no persistence.
"""

from typing import Dict
import uuid
from ..game import Game

class GameStore:
    """Simple in-memory store for Game instances."""
    
    def __init__(self):
        self._games: Dict[str, Game] = {}
    
    def create_game(self) -> str:
        """Create a new game and return its ID."""
        game_id = str(uuid.uuid4())
        self._games[game_id] = Game()
        return game_id
    
    def get_game(self, game_id: str) -> Game:
        """Get a game by ID, raises KeyError if not found."""
        return self._games[game_id]
    
    def delete_game(self, game_id: str) -> None:
        """Delete a game by ID, raises KeyError if not found."""
        del self._games[game_id]
    
    def game_exists(self, game_id: str) -> bool:
        """Check if a game exists."""
        return game_id in self._games