from typing import Tuple

from models import PieceColour, PieceName
from pieces import Piece


class Rook(Piece):
    def __init__(self, colour: PieceColour, starting_position: Tuple[int, int] = None):
        super().__init__(colour, PieceName.ROOK, starting_position)

        if colour == PieceColour.WHITE:
            self.image = 'assets/wrook.png'
        else:
            self.image = "assets/brook.png"

    def raw_moves(self, board):
        (i, j) = self.current_position

        possible_moves = set()
        directions = {(1, 0), (0, 1), (0, -1), (-1, 0)}

        for direction in directions:
            blocked = False
            step = 1
            while step <= 7 and not blocked:
                new_i = i + direction[0] * step
                new_j = j + direction[1] * step
                if 0 <= new_i < 8 and 0 <= new_j < 8:
                    possible_moves.add((new_i, new_j))
                    if board.grid[new_i][new_j] is not None:
                        blocked = True
                else:
                    blocked = True

                step += 1

        return possible_moves

    def legal_moves(self, board):
        (i, j) = self.current_position
        possible_moves = self.raw_moves(board)
        legal_moves = []

        king_pos = board.get_king_pos(self.colour)
        piece = board.grid[i][j]

        if not self.moved:
            king_pos = board.get_king_pos(self.colour)
            king = board.get_piece_by_position(king_pos)

            if not king.moved:
                pieces_in_between = False
                if (king_pos == (0,4) and king.colour == PieceColour.WHITE) or (king_pos == (7,4) and king.colour == PieceColour.BLACK):
                    if king_pos[1] > j:
                        for y in range(king_pos[1] - j - 1):
                            if board.get_piece_by_position((i, y + 1)) is not None:
                                pieces_in_between = True

                        if not pieces_in_between:
                            legal_moves.append(king_pos)

                    else:
                        # king_pos[1] < j:
                        for y in range(j - king_pos[1] - 1):
                            if board.get_piece_by_position((i, king_pos[1] + y + 1)) is not None:
                                pieces_in_between = True

                        if not pieces_in_between:
                            legal_moves.append(king_pos)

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
