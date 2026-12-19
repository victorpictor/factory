"""
Unit tests for Game class.
"""

import pytest
import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from game import Game

class TestGame:
    """Test suite for Game class."""
    
    def test_initialization(self):
        """Test game initialization."""
        game = Game()
        
        status = game.get_status()
        assert status['status'] == 'playing'
        assert status['current_player'] == 'X'
        assert status['winner'] is None
        assert 'board_state' in status
    
    def test_play_turn_success(self):
        """Test successful turn."""
        game = Game()
        
        result = game.play_turn(0, 0)
        assert result['success'] == True
        assert result['message'] == 'Move accepted'
        assert result['winner'] is None
        
        # Status should still be playing
        status = game.get_status()
        assert status['status'] == 'playing'
        assert status['current_player'] == 'O'  # Switched to O
    
    def test_play_turn_invalid_move(self):
        """Test invalid turn."""
        game = Game()
        
        # Make a valid move first
        game.play_turn(0, 0)
        
        # Try to make same move again
        result = game.play_turn(0, 0)
        assert result['success'] == False
        assert result['message'] == 'Invalid move'
        assert result['winner'] is None
    
    def test_play_turn_out_of_bounds(self):
        """Test out of bounds move."""
        game = Game()
        
        result = game.play_turn(-1, 0)
        assert result['success'] == False
        assert result['message'] == 'Invalid move'
    
    def test_play_turn_win_game(self):
        """Test playing until win."""
        game = Game()
        
        # Play a winning sequence for X (top row)
        game.play_turn(0, 0)  # X
        game.play_turn(1, 0)  # O
        game.play_turn(0, 1)  # X
        game.play_turn(1, 1)  # O
        result = game.play_turn(0, 2)  # X wins
        
        assert result['success'] == True
        assert result['winner'] == 'X'
        assert 'wins' in result['message'].lower()
        
        # Status should be won
        status = game.get_status()
        assert status['status'] == 'won'
        assert status['winner'] == 'X'
    
    def test_play_turn_after_win(self):
        """Test trying to play after game is won."""
        game = Game()
        
        # Play until win
        game.play_turn(0, 0)  # X
        game.play_turn(1, 0)  # O
        game.play_turn(0, 1)  # X
        game.play_turn(1, 1)  # O
        game.play_turn(0, 2)  # X wins
        
        # Try to play another move
        result = game.play_turn(1, 2)
        assert result['success'] == False
        assert 'already over' in result['message'].lower()
        assert result['winner'] == 'X'
    
    def test_restart(self):
        """Test game restart."""
        game = Game()
        
        # Make some moves
        game.play_turn(0, 0)
        game.play_turn(0, 1)
        
        # Restart game
        restart_result = game.restart()
        
        assert restart_result['status'] == 'playing'
        assert restart_result['current_player'] == 'X'
        assert 'restarted' in restart_result['message']
        
        # Should be able to make moves again
        result = game.play_turn(0, 0)
        assert result['success'] == True
    
    def test_get_status_after_moves(self):
        """Test status after multiple moves."""
        game = Game()
        
        # Make a few moves
        game.play_turn(0, 0)  # X
        game.play_turn(0, 1)  # O
        
        status = game.get_status()
        assert status['status'] == 'playing'
        assert status['current_player'] == 'X'  # Back to X
        
        # Board state should be a string
        assert isinstance(status['board_state'], str)
    
    def test_get_board(self):
        """Test getting board object."""
        game = Game()
        
        board = game.get_board()
        assert board is not None
        assert hasattr(board, 'make_move')
        assert hasattr(board, 'get_winner')
        
        # Can use board directly
        result = board.make_move(0, 0)
        assert result == True
    
    def test_complete_game_scenario(self):
        """Test a complete game scenario."""
        game = Game()
        
        # Play a complete game (top row win for X)
        moves = [
            (0, 0),  # X
            (1, 0),  # O  
            (0, 1),  # X
            (1, 1),  # O
            (0, 2),  # X wins
        ]
        
        results = []
        for move in moves:
            results.append(game.play_turn(*move))
        
        # Check last result indicates win
        last_result = results[-1]
        assert last_result['winner'] == 'X'
        assert last_result['success'] == True
        assert 'wins' in last_result['message'].lower()
        
        # Status should reflect win
        status = game.get_status()
        assert status['status'] == 'won'
        assert status['winner'] == 'X'
    
    def test_game_over_state_handling(self):
        """Test trying to play after game is won with message validation."""
        game = Game()
        
        # Play until win
        game.play_turn(0, 0)  # X
        game.play_turn(1, 0)  # O
        game.play_turn(0, 1)  # X
        game.play_turn(1, 1)  # O
        game.play_turn(0, 2)  # X wins
        
        # Try to play another move after game is over
        result = game.play_turn(1, 2)
        assert result['success'] == False
        assert 'already over' in result['message'].lower()
        assert result['winner'] == 'X'
    
    def test_win_message_validation(self):
        """Test that win messages contain 'wins'."""
        game = Game()
        
        # Play until X wins (top row)
        game.play_turn(0, 0)  # X
        game.play_turn(1, 0)  # O
        game.play_turn(0, 1)  # X
        game.play_turn(1, 1)  # O
        result = game.play_turn(0, 2)  # X wins
        
        assert result['success'] == True
        assert result['winner'] == 'X'
        assert 'wins' in result['message'].lower()
        
        # Test with O win (vertical in column 2)
        game2 = Game()
        game2.play_turn(0, 0)  # X at (0,0)
        game2.play_turn(0, 2)  # O at (0,2)
        game2.play_turn(1, 0)  # X at (1,0)
        game2.play_turn(1, 2)  # O at (1,2)
        game2.play_turn(0, 1)  # X at (0,1)
        result2 = game2.play_turn(2, 2)  # O at (2,2) - O wins vertically in column 2
        
        assert result2['success'] == True
        assert result2['winner'] == 'O'
        assert 'wins' in result2['message'].lower()
    
    def test_complete_game_scenario_with_validation(self):
        """Test complete game scenario with comprehensive validation (from original test_implementation.py)."""
        game = Game()
        
        # Play a complete game exactly as in test_implementation.py
        moves = [(0, 0), (1, 0), (0, 1), (1, 1), (0, 2)]
        results = []
        for move in moves:
            results.append(game.play_turn(*move))
        
        # Validate final result as in original test
        final_result = results[-1]
        assert final_result['winner'] == 'X', "X should win"
        assert 'wins' in final_result['message'].lower(), "Should report win"
        
        # Test game over state handling exactly as in original test
        result = game.play_turn(1, 2)
        assert result['success'] == False, "Should not allow moves after game over"
        assert 'already over' in result['message'].lower(), "Should report game over"