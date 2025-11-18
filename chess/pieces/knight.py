from typing import Tuple

from models import PieceColour, PieceName
from pieces import Piece


class Knight(Piece):
    def __init__(self, colour: PieceColour, starting_position: Tuple[int, int] = None):
        super().__init__(colour, PieceName.KNIGHT, starting_position)

        if colour == PieceColour.WHITE:
            self.image = 'assets/wknight.png'
        else:
            self.image = "assets/bknight.png"

    def raw_moves(self, board):
        (i, j) = self.current_position
        possible_moves = [(i + 2, j + 1), (i + 2, j - 1), (i - 2, j + 1), (i - 2, j - 1), (i + 1, j + 2),
                          (i + 1, j - 2), (i - 1, j + 2), (i - 1, j - 2)]

        return set(possible_moves)

    def legal_moves(self, board):
        (i, j) = self.current_position
        legal_moves = []
        possible_moves = self.raw_moves(board)

        king_pos = board.get_king_pos(self.colour)
        piece = board.grid[i][j]

        for move in possible_moves:
            if 0 <= move[0] < 8 and 0 <= move[1] < 8:
                temp = board.grid[move[0]][move[1]]
                board.grid[move[0]][move[1]] = piece
                board.grid[i][j] = None

                in_check = board.check_if_king_is_in_check(self.colour, king_pos)

                board.grid[i][j] = piece
                board.grid[move[0]][move[1]] = temp

                if not in_check:
                    if board.grid[move[0]][move[1]] is None:
                        legal_moves.append(move)
                    else:
                        opposition_colour = board.grid[move[0]][move[1]].colour
                        if opposition_colour != self.colour:
                            legal_moves.append(move)

        return set(legal_moves)
