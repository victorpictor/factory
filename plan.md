# Tic-Tac-Toe Game Logic Implementation Plan

## Overview
Create a Python module implementing tic-tac-toe game logic only, with comprehensive unit tests.

## Core Components

### 1. Board Class (`board.py`)
**Purpose**: Represent the 3×3 game board state.

**Attributes**:
- `grid`: 3×3 list with values 'X', 'O', or ''
- `current_player`: Tracks whose turn it is ('X' or 'O')

**Methods**:
- `__init__()`: Initialize empty board, 'X' starts
- `__str__()`: String representation for debugging
- `make_move(row, col)`: Place current player's symbol if cell empty
- `is_valid_move(row, col)`: Check if move is legal
- `is_full()`: Check if all cells occupied
- `get_winner()`: Return 'X', 'O', or None if no winner
- `reset()`: Clear board and reset to initial state

### 2. Game Class (`game.py`)
**Purpose**: Orchestrate game flow using Board.

**Methods**:
- `__init__()`: Create new Board instance
- `play_turn(row, col)`: Execute one player move
- `get_status()`: Return game state (playing, won, draw)
- `restart()`: Reset game for new round

## Implementation Plan

### Phase 1: Setup (Day 1)
1. Create project structure
2. Write Board class skeleton with placeholder methods
3. Set up testing environment (pytest)

### Phase 2: Board Implementation (Day 2)
1. Implement Board.grid initialization
2. Write `make_move()` with validation
3. Implement `is_valid_move()` and `is_full()`
4. Add `get_winner()` checking all win conditions:
   - Horizontal rows
   - Vertical columns
   - Two diagonals

### Phase 3: Game Flow (Day 3)
1. Implement Game class coordinating Board
2. Add turn switching logic
3. Create status reporting
4. Add restart functionality

### Phase 4: Testing (Day 4)
1. Write unit tests for all Board methods
2. Test Game class integration
3. Add edge case tests
4. Verify complete game scenarios

## File Structure
```
tic-tac-toe/
├── src/
│   ├── __init__.py
│   ├── board.py          # Board logic
│   └── game.py           # Game orchestration
├── tests/
│   ├── __init__.py
│   ├── test_board.py     # Board unit tests
│   └── test_game.py      # Game unit tests
├── requirements.txt      # pytest dependency
└── README.md            # Usage documentation
```

## Test Cases to Cover

1. **Valid moves**: Should succeed on empty cells
2. **Invalid moves**: Should fail on occupied cells or out-of-bounds
3. **Win detection**: Test all 8 winning patterns
4. **Draw detection**: Full board with no winner
5. **Turn switching**: Alternation between X and O
6. **Game reset**: Should return to initial state

## Success Criteria
1. All game logic functions correctly
2. 100% test coverage of public methods
3. Clear, documented API
4. No external dependencies beyond pytest
5. Clean, maintainable Python code

This focused plan delivers pure game logic without UI, perfect for integration into larger systems or as a learning exercise.