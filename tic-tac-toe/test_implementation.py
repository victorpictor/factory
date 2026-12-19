#!/usr/bin/env python3
"""
Test script for tic-tac-toe implementation.
"""

import sys
import os

# Set up path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

try:
    from board import Board
    from game import Game
    
    print("=" * 50)
    print("Tic-Tac-Toe Implementation Test")
    print("=" * 50)
    
    # Test Board class
    print("\n1. Testing Board class...")
    
    # Test initialization
    board = Board()
    assert board.current_player == 'X', "FAIL: Initial player should be X"
    print("✓ Board initialization")
    
    # Test valid move
    assert board.make_move(0, 0) == True, "FAIL: Valid move should succeed"
    assert board.grid[0][0] == 'X', "FAIL: Cell should contain X"
    assert board.current_player == 'O', "FAIL: Player should switch to O"
    print("✓ Valid move execution")
    
    # Test invalid move (occupied cell)
    assert board.make_move(0, 0) == False, "FAIL: Occupied cell move should fail"
    print("✓ Invalid move rejection")
    
    # Test win detection
    board2 = Board()
    # Create horizontal win for X
    moves = [(0,0), (1,0), (0,1), (1,1), (0,2)]
    for row, col in moves:
        board2.make_move(row, col)
    assert board2.get_winner() == 'X', "FAIL: Should detect horizontal win"
    print("✓ Win detection")
    
    # Test reset
    board3 = Board()
    board3.make_move(0, 0)
    board3.reset()
    assert board3.current_player == 'X', "FAIL: Reset should set player to X"
    assert board3.move_count == 0, "FAIL: Reset should set move count to 0"
    print("✓ Board reset")
    
    # Test Game class
    print("\n2. Testing Game class...")
    
    # Test initialization
    game = Game()
    status = game.get_status()
    assert status['status'] == 'playing', "FAIL: Initial status should be playing"
    print("✓ Game initialization")
    
    # Test valid move
    result = game.play_turn(1, 1)
    assert result['success'] == True, "FAIL: Valid move should succeed"
    print("✓ Game move execution")
    
    # Test invalid move
    result = game.play_turn(1, 1)  # Same cell
    assert result['success'] == False, "FAIL: Invalid move should fail"
    print("✓ Invalid move handling")
    
    # Test game restart
    game.restart()
    status = game.get_status()
    assert status['current_player'] == 'X', "FAIL: Restart should reset to X"
    print("✓ Game restart")
    
    # Test complete game scenario
    print("\n3. Testing complete game scenario...")
    game2 = Game()
    
    # Play until X wins
    moves = [(0,0), (1,0), (0,1), (1,1), (0,2)]
    results = []
    for move in moves:
        results.append(game2.play_turn(*move))
    
    final_result = results[-1]
    assert final_result['winner'] == 'X', "FAIL: X should win"
    assert 'wins' in final_result['message'].lower(), "FAIL: Should report win"
    print("✓ Complete game with win")
    
    # Test game over state
    result = game2.play_turn(1, 2)
    assert result['success'] == False, "FAIL: Should not allow moves after game over"
    assert 'already over' in result['message'].lower(), "FAIL: Should report game over"
    print("✓ Game over state handling")
    
    print("\n" + "=" * 50)
    print("ALL TESTS PASSED!")
    print("=" * 50)
    print("\nThe tic-tac-toe implementation is working correctly.")
    
except ImportError as e:
    print(f"IMPORT ERROR: {e}")
    print("Make sure you're running from the tic-tac-toe directory")
    sys.exit(1)
except AssertionError as e:
    print(f"TEST FAILED: {e}")
    sys.exit(1)
except Exception as e:
    print(f"UNEXPECTED ERROR: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)