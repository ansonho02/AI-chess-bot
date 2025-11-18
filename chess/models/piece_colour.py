from enum import Enum

class PieceColour(Enum):
    BLACK = 'black'
    WHITE = 'white'

    def __str__(self):
        return self.value
