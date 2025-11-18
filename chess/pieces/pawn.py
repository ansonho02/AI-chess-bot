from typing import Tuple

from models import PieceColour, PieceName
from pieces import Piece


class Pawn(Piece):
    def __init__(self, colour: PieceColour, starting_position: Tuple[int, int] = None):
        super().__init__(colour, PieceName.PAWN, starting_position)

        if colour == PieceColour.WHITE:
            self.image = 'assets/wpawn.png'
        else:
            self.image = "assets/bpawn.png"

    def raw_moves(self, board):
        (i, j) = self.current_position
        possible_moves = set()

        if self.colour == PieceColour.BLACK:
            if not self.moved:
                possible_moves.add((i - 1, j))
                if board.grid[i - 1][j] is None:
                    possible_moves.add((i - 2, j))

            if (0 <= i - 1 < 8 and 0 <= j < 8) and board.grid[i - 1][j] is None:
                possible_moves.add((i - 1, j))
            if 0 <= i - 1 < 8 and 0 <= j - 1 < 8:
                possible_moves.add((i - 1, j - 1))
            if 0 <= i - 1 < 8 and 0 <= j + 1 < 8:
                possible_moves.add((i - 1, j + 1))

        if self.colour == PieceColour.WHITE:
            if not self.moved:
                possible_moves.add((i + 1, j))
                if board.grid[i + 1][j] is None:
                    possible_moves.add((i + 2, j))

            if (0 <= i + 1 < 8 and 0 <= j < 8) and board.grid[i + 1][j] is None:
                possible_moves.add((i + 1, j))
            if 0 <= i + 1 < 8 and 0 <= j + 1 < 8:
                possible_moves.add((i + 1, j + 1))
            if 0 <= i + 1 < 8 and 0 <= j - 1 < 8:
                possible_moves.add((i + 1, j - 1))

        return possible_moves

    def legal_moves(self, board):
        (i, j) = self.current_position

        legal_moves = set()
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
                        if move[1] == j:
                            legal_moves.add(move)
                    else:
                        opposition_colour = board.grid[move[0]][move[1]].colour
                        if opposition_colour != self.colour and move[1] != j:
                            legal_moves.add(move)

        return legal_moves
