from typing import Tuple

from models import PieceColour, PieceName
from pieces import Piece


class Bishop(Piece):
    def __init__(self, colour: PieceColour, starting_position: Tuple[int, int] = None):
        super().__init__(colour, PieceName.BISHOP, starting_position)

        if colour == PieceColour.WHITE:
            self.image = 'assets/wbishop.png'
        else:
            self.image = "assets/bbishop.png"

    def raw_moves(self, board):
        (i, j) = self.current_position
        possible_moves = {}
        directions = {(1, 1): False, (1, -1): False, (-1, -1): False, (-1, 1): False}

        for direction in directions:
            blocked = False
            step = 1
            while step <= 7 and not blocked:
                new_i = i + direction[0] * step
                new_j = j + direction[1] * step
                if 0 <= new_i < 8 and 0 <= new_j < 8:
                    possible_moves[(new_i, new_j)] = direction
                    if board.grid[new_i][new_j] is not None:
                        blocked = True
                else:
                    blocked = True

                step += 1

        return set(possible_moves)

    def legal_moves(self, board):
        (i, j) = self.current_position
        possible_moves = self.raw_moves(board)
        legal_moves = []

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
