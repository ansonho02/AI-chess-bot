from typing import Tuple

from models import PieceColour, PieceName
from pieces import Piece


class King(Piece):
    def __init__(self, colour: PieceColour, starting_position: Tuple[int, int] = None):
        super().__init__(colour, PieceName.KING, starting_position)

        if colour == PieceColour.WHITE:
            self.image = 'assets/wking.png'
        else:
            self.image = "assets/bking.png"

    def raw_moves(self, board):
        (i, j) = self.current_position
        possible_moves = [(i, j + 1), (i, j - 1), (i + 1, j), (i - 1, j), (i + 1, j + 1), (i + 1, j - 1),
                          (i - 1, j + 1), (i - 1, j - 1)]
        return set(possible_moves)

    def legal_moves(self, board):
        (i, j) = self.current_position
        king_pos = board.get_king_pos(self.colour)
        legal_moves = []
        king = board.grid[king_pos[0]][king_pos[1]]
        possible_moves = self.raw_moves(board)
        can_castle_1 = True
        can_castle_2 = True
        can_castle_3 = True
        can_castle_4 = True


        for move in possible_moves:
            if 0 <= move[0] < 8 and 0 <= move[1] < 8:
                temp = board.grid[move[0]][move[1]]
                board.grid[move[0]][move[1]] = king
                board.grid[i][j] = None

                in_check = board.check_if_king_is_in_check(self.colour, (move[0], move[1]))

                board.grid[i][j] = king
                board.grid[move[0]][move[1]] = temp

                if not in_check:
                    if board.grid[move[0]][move[1]] is None:
                        legal_moves.append(move)
                    else:
                        opposition_colour = board.grid[move[0]][move[1]].colour
                        if opposition_colour != self.colour:
                            legal_moves.append(move)

        if not self.moved:
            if self.colour == PieceColour.WHITE:
                piece = board.get_piece_by_position((0, 0))
                if piece is not None and piece.name == PieceName.ROOK and not piece.moved:
                    if (board.get_piece_by_position((0, 1)) is not None or
                            board.get_piece_by_position((0, 2)) is not None or
                            board.get_piece_by_position((0, 3)) is not None):
                        can_castle_1 = False

                    if can_castle_1:
                        for i in range(8):
                            for j in range(8):
                                piece = board.get_piece_by_position((i, j))
                                if piece is not None and piece.colour == PieceColour.BLACK:
                                    if ((0, 1) in piece.raw_moves(board) or
                                            (0, 2) in piece.raw_moves(board) or
                                            (0, 3) in piece.raw_moves(board)):
                                        can_castle_1 = False
                                        break
                            if not can_castle_1:
                                break

                if (can_castle_1 and
                        not self.moved and
                        not board.check_if_king_is_in_check(self.colour, self.current_position)):
                    legal_moves.append((0, 0))

                piece = board.get_piece_by_position((0, 7))
                if piece is not None and piece.name == PieceName.ROOK and not piece.moved:
                    if (board.get_piece_by_position((0, 6)) is not None or
                            board.get_piece_by_position((0, 5)) is not None):
                        can_castle_2 = False

                    if can_castle_2:
                        for i in range(8):
                            for j in range(8):
                                piece = board.get_piece_by_position((i, j))
                                if piece is not None and piece.colour == PieceColour.BLACK:
                                    if (0, 6) in piece.raw_moves(board) or (0, 5) in piece.raw_moves(board):
                                        can_castle_2 = False
                                        break
                            if not can_castle_2:
                                break

                if (can_castle_2 and
                        not self.moved and
                        not board.check_if_king_is_in_check(self.colour, self.current_position)):
                    legal_moves.append((0, 7))

            else:
                piece = board.get_piece_by_position((7, 0))
                if piece is not None and piece.name == PieceName.ROOK and not piece.moved:
                    if (board.get_piece_by_position((7, 1)) is not None or
                            board.get_piece_by_position((7, 2)) is not None or
                            board.get_piece_by_position((7, 3)) is not None):
                        can_castle_3 = False

                    if can_castle_3:
                        for i in range(8):
                            for j in range(8):
                                piece = board.get_piece_by_position((i, j))
                                if piece is not None and piece.colour == PieceColour.WHITE:
                                    if ((7, 1) in piece.raw_moves(board) or
                                            (7, 2) in piece.raw_moves(board) or
                                            (7, 3) in piece.raw_moves(board)):
                                        can_castle_3 = False
                                        break
                            if not can_castle_3:
                                break

                if (can_castle_3 and
                        not self.moved and
                        not board.check_if_king_is_in_check(self.colour, self.current_position)):
                    legal_moves.append((7, 0))

                piece = board.get_piece_by_position((7, 7))
                if piece is not None and piece.name == PieceName.ROOK and not piece.moved:
                    if (board.get_piece_by_position((7, 6)) is not None or
                            board.get_piece_by_position((7, 5)) is not None):
                        can_castle_4 = False

                    if can_castle_4:
                        for i in range(8):
                            for j in range(8):
                                piece = board.get_piece_by_position((i, j))
                                if piece is not None and piece.colour == PieceColour.WHITE:
                                    if ((7, 6) in piece.raw_moves(board) or
                                            (7, 5) in piece.raw_moves(board)):
                                        can_castle_4 = False
                                        break
                            if not can_castle_4:
                                break

                if (can_castle_4 and
                        not self.moved and
                        not board.check_if_king_is_in_check(self.colour, self.current_position)):
                    legal_moves.append((7, 7))

        return set(legal_moves)
