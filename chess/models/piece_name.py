from enum import Enum

class PieceName(Enum):
    PAWN = 'pawn'
    KNIGHT = 'knight'
    ROOK = 'rook'
    BISHOP = 'bishop'
    QUEEN = 'queen'
    KING = 'king'

    def __str__(self):
        return self.value
