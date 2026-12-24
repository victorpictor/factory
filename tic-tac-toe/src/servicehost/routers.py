"""
FastAPI router for tic-tac-toe game endpoints.
"""

from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel
from typing import List, Optional

from ..game import Game
from .store import GameStore

router = APIRouter()
game_store = GameStore()


class MoveRequest(BaseModel):
    """Request model for making a move."""
    row: int
    col: int


class MoveResponse(BaseModel):
    """Response model for move result."""
    row: int
    col: int


class GameStateResponse(BaseModel):
    """Response model for game state."""
    id: str
    board: List[List[Optional[str]]]
    current_player: str
    status: str
    winner: Optional[str] = None


class CreateGameResponse(BaseModel):
    """Response model for game creation."""
    id: str
    board: List[List[Optional[str]]]
    current_player: str
    status: str
    winner: Optional[str] = None


class MoveResultResponse(BaseModel):
    """Response model for move result."""
    id: str
    board: List[List[Optional[str]]]
    current_player: str
    status: str
    winner: Optional[str] = None
    success: bool
    message: str


@router.post("/games", response_model=CreateGameResponse, status_code=status.HTTP_201_CREATED)
def create_game():
    """Create a new tic-tac-toe game."""
    game_id = game_store.create_game()
    game = game_store.get_game(game_id)
    
    # Get initial game state
    status_data = game.get_status()
    
    return CreateGameResponse(
        id=game_id,
        board=game.board.grid,  # Direct access to grid for board state
        current_player=status_data["current_player"],
        status=status_data["status"],
        winner=status_data["winner"]
    )


@router.get("/games/{game_id}", response_model=GameStateResponse)
def get_game(game_id: str):
    """Get the current state of a game."""
    try:
        game = game_store.get_game(game_id)
    except KeyError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Game with id {game_id} not found"
        )
    
    status_data = game.get_status()
    
    return GameStateResponse(
        id=game_id,
        board=game.board.grid,
        current_player=status_data["current_player"],
        status=status_data["status"],
        winner=status_data["winner"]
    )


@router.post("/games/{game_id}/moves", response_model=MoveResultResponse)
def make_move(game_id: str, move: MoveRequest):
    """Make a move in a game."""
    try:
        game = game_store.get_game(game_id)
    except KeyError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Game with id {game_id} not found"
        )
    
    # Try to make the move
    result = game.play_turn(move.row, move.col)
    
    if not result["success"]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=result["message"]
        )
    
    # Return updated game state
    status_data = game.get_status()
    
    return MoveResultResponse(
        id=game_id,
        board=game.board.grid,
        current_player=status_data["current_player"],
        status=status_data["status"],
        winner=status_data["winner"],
        success=result["success"],
        message=result["message"]
    )


@router.get("/games/{game_id}/moves", response_model=List[MoveResponse])
def get_available_moves(game_id: str):
    """Get available moves for a game."""
    try:
        game = game_store.get_game(game_id)
    except KeyError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Game with id {game_id} not found"
        )
    
    # Get available moves from board
    available_moves = game.board.get_available_moves()
    
    # Convert to response format
    return [MoveResponse(row=row, col=col) for row, col in available_moves]