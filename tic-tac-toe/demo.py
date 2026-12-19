#!/usr/bin/env python3
"""
Demo script showing tic-tac-toe game usage.
"""

import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from game import Game

def print_board(board_str):
    """Print the board nicely."""
    print("\nCurrent Board:")
    print("  0 1 2")
    for i, row_str in enumerate(board_str.split('\n')):
        if '-----' not in row_str:
            cells = row_str.split('|')
            row_display = f"{i} "
            for cell in cells:
                row_display += f"{cell if cell.strip() else '_'} "
            print(row_display)

def main():
    """Run a demo game."""
    print("=" * 40)
    print("Tic-Tac-Toe Game Demo")
    print("=" * 40)
    
    # Create game
    game = Game()
    
    # Predefined moves for a demo game (X wins in top row)
    demo_moves = [
        (0, 0),  # X
        (1, 0),  # O
        (0, 1),  # X
        (1, 1),  # O
        (0, 2),  # X wins
    ]
    
    print("\nStarting new game...")
    print("X goes first!")
    
    # Play demo moves
    for i, (row, col) in enumerate(demo_moves):
        print(f"\n--- Turn {i+1} ---")
        
        status = game.get_status()
        print_board(status['board_state'])
        print(f"\nCurrent player: {status['current_player']}")
        
        result = game.play_turn(row, col)
        
        if result['success']:
            print(f"Move: {status['current_player']} at ({row}, {col})")
            print(f"Result: {result['message']}")
        else:
            print(f"Invalid move attempted at ({row}, {col})")
            print(f"Error: {result['message']}")
    
    # Final status
    print("\n" + "=" * 40)
    print("Game Over!")
    print("=" * 40)
    
    final_status = game.get_status()
    print_board(final_status['board_state'])
    print(f"\nGame status: {final_status['status']}")
    if final_status['winner']:
        print(f"Winner: {final_status['winner']}")
    
    # Restart demo
    print("\n" + "=" * 40)
    print("Restarting game...")
    print("=" * 40)
    
    game.restart()
    status = game.get_status()
    print(f"Game restarted. Current player: {status['current_player']}")
    print_board(status['board_state'])
    
    print("\nDemo complete!")

if __name__ == "__main__":
    main()