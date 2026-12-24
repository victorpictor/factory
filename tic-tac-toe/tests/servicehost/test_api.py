"""
Test suite for Tic-Tac-Toe REST API.

Tests cover the FastAPI endpoints for game management.
"""

import json
import sys
import os

# Add project root to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

import pytest
from fastapi.testclient import TestClient


# Import will fail until we create the servicehost module
# We'll handle this by trying to import and skipping if not available


class TestAPICreateGame:
    """@AC-01: POST /games creates a new game and returns its id and initial state"""
    
    def test_create_game_returns_id_and_initial_state(self):
        """Scenario: Creating a new game returns game id and initial state"""
        # Arrange - Skip if module not available
        try:
            from src.servicehost.main import app
        except ImportError:
            pytest.skip("servicehost module not yet implemented")
        
        client = TestClient(app)
        
        # Act
        response = client.post("/games")
        
        # Assert
        assert response.status_code == 201
        data = response.json()
        assert "id" in data
        assert "board" in data
        assert "current_player" in data
        assert data["current_player"] == "X"
        assert "status" in data
        assert data["status"] == "playing"
        assert "winner" in data
        assert data["winner"] is None


class TestAPIGetGame:
    """@AC-02: GET /games/{id} returns board state, current player, and game status"""
    
    def test_get_game_returns_state(self):
        """Scenario: Getting an existing game returns its current state"""
        try:
            from src.servicehost.main import app
        except ImportError:
            pytest.skip("servicehost module not yet implemented")
        
        client = TestClient(app)
        
        # Arrange - Create a game first
        create_response = client.post("/games")
        game_id = create_response.json()["id"]
        
        # Act
        response = client.get(f"/games/{game_id}")
        
        # Assert
        assert response.status_code == 200
        data = response.json()
        assert "board" in data
        assert "current_player" in data
        assert data["current_player"] == "X"
        assert "status" in data
        assert data["status"] == "playing"
        assert "winner" in data
        assert data["winner"] is None
    
    def test_get_unknown_game_returns_404(self):
        """Scenario: Getting a non-existent game returns 404 error"""
        try:
            from src.servicehost.main import app
        except ImportError:
            pytest.skip("servicehost module not yet implemented")
        
        client = TestClient(app)
        
        # Act
        response = client.get("/games/nonexistent-id")
        
        # Assert
        assert response.status_code == 404
        assert "detail" in response.json()


class TestAPIMakeMove:
    """@AC-03: POST /games/{id}/moves with valid row/col returns updated state"""
    
    def test_make_valid_move_returns_updated_state(self):
        """Scenario: Making a valid move returns the updated game state"""
        try:
            from src.servicehost.main import app
        except ImportError:
            pytest.skip("servicehost module not yet implemented")
        
        client = TestClient(app)
        
        # Arrange - Create a game
        create_response = client.post("/games")
        game_id = create_response.json()["id"]
        
        # Act - Make a valid move
        move_data = {"row": 0, "col": 0}
        response = client.post(f"/games/{game_id}/moves", json=move_data)
        
        # Assert
        assert response.status_code == 200
        data = response.json()
        assert "board" in data
        assert "current_player" in data
        assert data["current_player"] == "O"  # Player switched after move
        assert "status" in data
        assert "winner" in data
        assert "success" in data
        assert data["success"] is True
        assert "message" in data


class TestAPIInvalidMove:
    """@AC-04: POST /games/{id}/moves with invalid row/col returns 4xx error"""
    
    def test_make_invalid_move_returns_error(self):
        """Scenario: Making an invalid move returns 400 error"""
        try:
            from src.servicehost.main import app
        except ImportError:
            pytest.skip("servicehost module not yet implemented")
        
        client = TestClient(app)
        
        # Arrange - Create a game and make a move
        create_response = client.post("/games")
        game_id = create_response.json()["id"]
        
        # Make first move
        move_data = {"row": 0, "col": 0}
        client.post(f"/games/{game_id}/moves", json=move_data)
        
        # Try to make the same move again (invalid)
        response = client.post(f"/games/{game_id}/moves", json=move_data)
        
        # Assert
        assert response.status_code == 400
        error_data = response.json()
        assert "detail" in error_data
    
    def test_make_out_of_bounds_move_returns_error(self):
        """Scenario: Making an out-of-bounds move returns 400 error"""
        try:
            from src.servicehost.main import app
        except ImportError:
            pytest.skip("servicehost module not yet implemented")
        
        client = TestClient(app)
        
        # Arrange - Create a game
        create_response = client.post("/games")
        game_id = create_response.json()["id"]
        
        # Act - Try to make an out-of-bounds move
        move_data = {"row": 5, "col": 5}  # Invalid indices
        response = client.post(f"/games/{game_id}/moves", json=move_data)
        
        # Assert
        assert response.status_code == 400
        error_data = response.json()
        assert "detail" in error_data


class TestAPIMoveUnknownGame:
    """@AC-05: POST /games/{id}/moves for unknown game returns 404 error"""
    
    def test_move_on_unknown_game_returns_404(self):
        """Scenario: Making a move on a non-existent game returns 404 error"""
        try:
            from src.servicehost.main import app
        except ImportError:
            pytest.skip("servicehost module not yet implemented")
        
        client = TestClient(app)
        
        # Act
        move_data = {"row": 0, "col": 0}
        response = client.post("/games/nonexistent-id/moves", json=move_data)
        
        # Assert
        assert response.status_code == 404
        error_data = response.json()
        assert "detail" in error_data


class TestAPIGetAvailableMoves:
    """@AC-06: GET /games/{id}/moves returns available_moves() output"""
    
    def test_get_available_moves_returns_list(self):
        """Scenario: Getting available moves returns list of empty cells"""
        try:
            from src.servicehost.main import app
        except ImportError:
            pytest.skip("servicehost module not yet implemented")
        
        client = TestClient(app)
        
        # Arrange - Create a game
        create_response = client.post("/games")
        game_id = create_response.json()["id"]
        
        # Act
        response = client.get(f"/games/{game_id}/moves")
        
        # Assert
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        assert len(data) == 9  # All cells empty initially
        # Check format of moves
        for move in data:
            assert "row" in move
            assert "col" in move
            assert isinstance(move["row"], int)
            assert isinstance(move["col"], int)
    
    def test_get_available_moves_after_some_moves(self):
        """Scenario: Available moves decrease as game progresses"""
        try:
            from src.servicehost.main import app
        except ImportError:
            pytest.skip("servicehost module not yet implemented")
        
        client = TestClient(app)
        
        # Arrange - Create a game and make a move
        create_response = client.post("/games")
        game_id = create_response.json()["id"]
        
        move_data = {"row": 0, "col": 0}
        client.post(f"/games/{game_id}/moves", json=move_data)
        
        # Act
        response = client.get(f"/games/{game_id}/moves")
        
        # Assert
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 8  # One cell occupied
        # Move (0, 0) should not be in available moves
        assert {"row": 0, "col": 0} not in [{"row": m["row"], "col": m["col"]} for m in data]


class TestAPIGameCompletion:
    """Additional tests for game completion scenarios"""
    
    def test_complete_game_flow(self):
        """Scenario: Complete game flow from creation to win"""
        try:
            from src.servicehost.main import app
        except ImportError:
            pytest.skip("servicehost module not yet implemented")
        
        client = TestClient(app)
        
        # Arrange - Create a game
        create_response = client.post("/games")
        game_id = create_response.json()["id"]
        
        # Make winning moves (X wins)
        moves = [(0, 0), (1, 0), (0, 1), (1, 1), (0, 2)]  # X gets top row
        
        for i, (row, col) in enumerate(moves):
            move_data = {"row": row, "col": col}
            response = client.post(f"/games/{game_id}/moves", json=move_data)
            
            if i == len(moves) - 1:
                # Last move should result in win
                assert response.status_code == 200
                data = response.json()
                assert data["status"] == "won"
                assert data["winner"] == "X"
                assert "Player X wins!" in data.get("message", "")
            else:
                assert response.status_code == 200
        
        # Try to make another move after game is over
        move_data = {"row": 2, "col": 0}
        response = client.post(f"/games/{game_id}/moves", json=move_data)
        assert response.status_code == 400  # Game over