"""
Board class for tic-tac-toe game.
Represents a 3×3 game board state.
"""

class Board:
    """Represents a tic-tac-toe game board."""
    
    def __init__(self):
        """Initialize an empty board with 'X' starting."""
        self.grid = [['' for _ in range(3)] for _ in range(3)]
        self.current_player = 'X'
        self.move_count = 0
    
    def __str__(self):
        """Return a string representation of the board for debugging."""
        rows = []
        for row in self.grid:
            row_str = '|'.join([cell if cell else ' ' for cell in row])
            rows.append(row_str)
        return '\n-----\n'.join(rows)
    
    def make_move(self, row, col):
        """
        Place current player's symbol at (row, col) if cell is empty.
        
        Args:
            row: Row index (0-2)
            col: Column index (0-2)
            
        Returns:
            bool: True if move was successful, False otherwise
        """
        if not self.is_valid_move(row, col):
            return False
        
        self.grid[row][col] = self.current_player
        self.move_count += 1
        
        # Switch player for next turn
        self.current_player = 'O' if self.current_player == 'X' else 'X'
        return True
    
    def is_valid_move(self, row, col):
        """
        Check if a move is legal.
        
        Args:
            row: Row index (0-2)
            col: Column index (0-2)
            
        Returns:
            bool: True if move is valid, False otherwise
        """
        # Check bounds
        if row < 0 or row > 2 or col < 0 or col > 2:
            return False
        
        # Check if cell is empty
        return self.grid[row][col] == ''
    
    def is_full(self):
        """
        Check if all cells are occupied.
        
        Returns:
            bool: True if board is full, False otherwise
        """
        return self.move_count >= 9
    
    def get_winner(self):
        """
        Determine if there's a winner.
        
        Returns:
            str: 'X' or 'O' if there's a winner, None otherwise
        """
        # Check rows
        for row in range(3):
            if (self.grid[row][0] == self.grid[row][1] == self.grid[row][2] 
                    and self.grid[row][0] != ''):
                return self.grid[row][0]
        
        # Check columns
        for col in range(3):
            if (self.grid[0][col] == self.grid[1][col] == self.grid[2][col] 
                    and self.grid[0][col] != ''):
                return self.grid[0][col]
        
        # Check diagonals
        if (self.grid[0][0] == self.grid[1][1] == self.grid[2][2] 
                and self.grid[0][0] != ''):
            return self.grid[0][0]
        
        if (self.grid[0][2] == self.grid[1][1] == self.grid[2][0] 
                and self.grid[0][2] != ''):
            return self.grid[0][2]
        
        return None
    
    def reset(self):
        """Clear board and reset to initial state."""
        self.grid = [['' for _ in range(3)] for _ in range(3)]
        self.current_player = 'X'
        self.move_count = 0
    
    def get_available_moves(self):
        """
        Get list of available moves.
        
        Returns:
            list: List of (row, col) tuples representing empty cells
        """
        moves = []
        for row in range(3):
            for col in range(3):
                if self.grid[row][col] == '':
                    moves.append((row, col))
        return moves
    
    def get_game_state(self):
        """
        Get the current game state.
        
        Returns:
            str: 'playing', 'won', or 'draw'
        """
        winner = self.get_winner()
        if winner:
            return 'won'
        elif self.is_full():
            return 'draw'
        else:
            return 'playing'