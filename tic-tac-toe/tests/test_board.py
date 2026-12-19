"""
Unit tests for Board class.
"""

import pytest
import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from board import Board

class TestBoard:
    """Test suite for Board class."""
    
    def test_initialization(self):
        """Test board initialization."""
        board = Board()
        assert board.current_player == 'X'
        assert board.move_count == 0
        
        # Check all cells are empty
        for row in range(3):
            for col in range(3):
                assert board.grid[row][col] == ''
    
    def test_str_representation(self):
        """Test string representation of board."""
        board = Board()
        str_rep = str(board)
        
        # Should have 5 lines (3 board rows + 2 separators)
        lines = str_rep.split('\n')
        assert len(lines) == 5
        
        # Each row should have pipes
        assert '|' in lines[0]
        assert '|' in lines[2]
        assert '|' in lines[4]
    
    def test_is_valid_move(self):
        """Test move validation."""
        board = Board()
        
        # All moves should be valid initially
        for row in range(3):
            for col in range(3):
                assert board.is_valid_move(row, col) == True
        
        # Out of bounds moves should be invalid
        assert board.is_valid_move(-1, 0) == False
        assert board.is_valid_move(3, 0) == False
        assert board.is_valid_move(0, -1) == False
        assert board.is_valid_move(0, 3) == False
    
    def test_make_move_success(self):
        """Test successful moves."""
        board = Board()
        
        # First move should be X
        assert board.make_move(0, 0) == True
        assert board.grid[0][0] == 'X'
        assert board.current_player == 'O'  # Should switch to O
        assert board.move_count == 1
        
        # Second move should be O
        assert board.make_move(0, 1) == True
        assert board.grid[0][1] == 'O'
        assert board.current_player == 'X'  # Should switch back to X
        assert board.move_count == 2
    
    def test_make_move_failure(self):
        """Test invalid moves."""
        board = Board()
        
        # Make a move
        assert board.make_move(0, 0) == True
        
        # Try to make same move again (should fail)
        assert board.make_move(0, 0) == False
        assert board.grid[0][0] == 'X'  # Should still be X
        
        # Try out of bounds moves
        assert board.make_move(-1, 0) == False
        assert board.make_move(3, 0) == False
    
    def test_is_full(self):
        """Test board fullness detection."""
        board = Board()
        
        # Board should not be full initially
        assert board.is_full() == False
        
        # Fill the board
        for i in range(3):
            for j in range(3):
                board.make_move(i, j)
        
        # Board should be full after 9 moves
        assert board.is_full() == True
    
    def test_get_winner_horizontal(self):
        """Test horizontal win detection."""
        board = Board()
        
        # Create a horizontal win for X in first row
        board.make_move(0, 0)  # X
        board.make_move(1, 0)  # O
        board.make_move(0, 1)  # X
        board.make_move(1, 1)  # O
        board.make_move(0, 2)  # X
        
        assert board.get_winner() == 'X'
    
    def test_get_winner_vertical(self):
        """Test vertical win detection."""
        board = Board()
        
        # Create a vertical win for O in first column
        board.make_move(0, 1)  # X
        board.make_move(0, 0)  # O
        board.make_move(1, 1)  # X
        board.make_move(1, 0)  # O
        board.make_move(2, 1)  # X
        board.make_move(2, 0)  # O
        
        assert board.get_winner() == 'O'
    
    def test_get_winner_diagonal(self):
        """Test diagonal win detection."""
        board = Board()
        
        # Create a diagonal win from top-left to bottom-right
        board.make_move(0, 0)  # X
        board.make_move(0, 1)  # O
        board.make_move(1, 1)  # X
        board.make_move(0, 2)  # O
        board.make_move(2, 2)  # X
        
        assert board.get_winner() == 'X'
    
    def test_get_winner_other_diagonal(self):
        """Test other diagonal win detection."""
        board = Board()
        
        # Create a diagonal win from top-right to bottom-left
        board.make_move(0, 2)  # X
        board.make_move(0, 0)  # O
        board.make_move(1, 1)  # X
        board.make_move(0, 1)  # O
        board.make_move(2, 0)  # X
        
        assert board.get_winner() == 'X'
    
    def test_get_winner_no_winner(self):
        """Test no winner scenario."""
        board = Board()
        
        # Make some moves that don't create a win
        board.make_move(0, 0)  # X
        board.make_move(0, 1)  # O
        
        assert board.get_winner() is None
    
    def test_reset(self):
        """Test board reset functionality."""
        board = Board()
        
        # Make some moves
        board.make_move(0, 0)
        board.make_move(0, 1)
        
        # Reset board
        board.reset()
        
        # Check if board is back to initial state
        assert board.current_player == 'X'
        assert board.move_count == 0
        
        for row in range(3):
            for col in range(3):
                assert board.grid[row][col] == ''
    
    def test_get_available_moves(self):
        """Test getting available moves."""
        board = Board()
        
        # Initially all 9 moves should be available
        moves = board.get_available_moves()
        assert len(moves) == 9
        assert (0, 0) in moves
        
        # Make a move
        board.make_move(0, 0)
        
        # Now 8 moves should be available
        moves = board.get_available_moves()
        assert len(moves) == 8
        assert (0, 0) not in moves
    
    def test_get_game_state(self):
        """Test getting game state."""
        board = Board()
        
        # Initially should be playing
        assert board.get_game_state() == 'playing'
        
        # Create a win
        board.make_move(0, 0)  # X
        board.make_move(1, 0)  # O
        board.make_move(0, 1)  # X
        board.make_move(1, 1)  # O
        board.make_move(0, 2)  # X
        
        assert board.get_game_state() == 'won'
        
        # Reset and test draw
        board.reset()
        # Simulate a draw (no winner, full board)
        # This is a valid draw sequence:
        # X O X
        # X O O  
        # O X X
        draw_moves = [
            (0, 0),  # X
            (0, 1),  # O
            (0, 2),  # X
            (1, 0),  # X
            (1, 1),  # O
            (2, 0),  # O
            (1, 2),  # O
            (2, 2),  # X
            (2, 1),  # X (last move)
        ]
        for move in draw_moves:
            board.make_move(*move)
        
        assert board.get_game_state() == 'draw'

# End of TestBoard class
