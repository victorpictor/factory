# Tic-Tac-Toe Game Logic

A pure Python implementation of tic-tac-toe game logic, perfect for integration into larger systems or as a learning exercise.

## Features

- **Board class**: Manages 3×3 game state with validation
- **Game class**: Orchestrates game flow and turn management
- **Complete win detection**: All 8 winning patterns (3 horizontal, 3 vertical, 2 diagonal)
- **Draw detection**: Full board with no winner
- **Turn switching**: Automatic alternation between X and O
- **Game reset**: Return to initial state
- **Comprehensive unit tests**: 100% test coverage

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd tic-tac-toe
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage

```python
from src.game import Game

# Create a new game
game = Game()

# Make a move
result = game.play_turn(0, 0)  # X plays at top-left
if result['success']:
    print(result['message'])

# Check game status
status = game.get_status()
print(f"Game status: {status['status']}")
print(f"Current player: {status['current_player']}")
print(f"Board:\n{status['board_state']}")

# Restart game
game.restart()
```

### Direct Board Usage

```python
from src.board import Board

board = Board()

# Make moves
board.make_move(0, 0)  # X
board.make_move(0, 1)  # O

# Check for winner
winner = board.get_winner()
if winner:
    print(f"Winner: {winner}")

# Check available moves
available = board.get_available_moves()
print(f"Available moves: {available}")
```

## Running Tests

Run all tests:
```bash
cd tic-tac-toe
python -m pytest tests/
```

Run specific test file:
```bash
python -m pytest tests/test_board.py
python -m pytest tests/test_game.py
```

With verbose output:
```bash
python -m pytest -v tests/
```

## API Reference

### Board Class

- `__init__()`: Initialize empty board (X starts)
- `make_move(row, col)`: Place current player's symbol
- `is_valid_move(row, col)`: Check if move is legal
- `is_full()`: Check if all cells occupied
- `get_winner()`: Return 'X', 'O', or None
- `reset()`: Clear board and reset
- `get_available_moves()`: List empty cells
- `get_game_state()`: Return 'playing', 'won', or 'draw'

### Game Class

- `__init__()`: Create new game with Board
- `play_turn(row, col)`: Execute player move
- `get_status()`: Return game state dict
- `restart()`: Reset game for new round
- `get_board()`: Get Board instance

## Test Coverage

The test suite covers:
- Valid and invalid moves
- All 8 winning patterns
- Draw detection
- Turn switching
- Game reset
- Edge cases

## License

This project is open source and available for any use.