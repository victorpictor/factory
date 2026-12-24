"""
Game class for tic-tac-toe game.
Orchestrates game flow using Board class.
"""

from .board import Board

class Game:
    """Orchestrates tic-tac-toe game flow."""
    
    def __init__(self):
        """Initialize a new game with a fresh board."""
        self.board = Board()
        self.status = 'playing'
    
    def play_turn(self, row, col):
        """
        Execute one player move.
        
        Args:
            row: Row index (0-2)
            col: Column index (0-2)
            
        Returns:
            dict: Result dictionary with keys:
                - success: bool indicating if move was valid
                - message: str describing the result
                - winner: str or None if there's a winner
        """
        if self.status != 'playing':
            return {
                'success': False,
                'message': 'Game is already over',
                'winner': self.board.get_winner()
            }
        
        success = self.board.make_move(row, col)
        if not success:
            return {
                'success': False,
                'message': 'Invalid move',
                'winner': None
            }
        
        # Update game status
        self.status = self.board.get_game_state()
        
        result = {
            'success': True,
            'message': 'Move accepted',
            'winner': self.board.get_winner()
        }
        
        if self.status == 'won':
            result['message'] = f'Player {result["winner"]} wins!'
        elif self.status == 'draw':
            result['message'] = 'Game ended in a draw!'
        
        return result
    
    def get_status(self):
        """
        Get the current game state.
        
        Returns:
            dict: Status dictionary with keys:
                - status: 'playing', 'won', or 'draw'
                - current_player: 'X' or 'O'
                - winner: str or None if there's a winner
                - board_state: string representation of the board
        """
        return {
            'status': self.status,
            'current_player': self.board.current_player,
            'winner': self.board.get_winner(),
            'board_state': str(self.board)
        }
    
    def restart(self):
        """Reset game for a new round."""
        self.board.reset()
        self.status = 'playing'
        return {
            'status': self.status,
            'current_player': self.board.current_player,
            'message': 'Game restarted'
        }
    
    def get_board(self):
        """
        Get the board object for direct manipulation if needed.
        
        Returns:
            Board: The game board instance
        """
        return self.board