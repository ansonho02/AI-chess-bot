import math
from typing import Tuple

from boards import Board
from models import PieceColour, PieceName
from strategies.strategy import Strategy


class OneStepAheadStrategy(Strategy):
    def __init__(self):
        pawn_score = [
            [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0],
            [0.5, 1.0, 1.0, -2.0, -2.0, 1.0, 1.0, 0.5],
            [0.5, -0.5, -1.0, 0.0, 0.0, -1.0, -0.5, 0.5],
            [0.0, 0.0, 0.0, 2.0, 2.0, 0.0, 0.0, 0.0],
            [0.5, 0.5, 1.0, 2.5, 2.5, 1.0, 0.5, 0.5],
            [1.0, 1.0, 2.0, 3.0, 3.0, 2.0, 1.0, 1.0],
            [5.0, 5.0, 5.0, 5.0, 5.0, 5.0, 5.0, 5.0],
            [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0],
        ]

        knight_score = [
            [-5.0, -4.0, -3.0, -3.0, -3.0, -3.0, -4.0, -5.0],
            [-4.0, -2.0, 0.0, 0.5, 0.5, 0.0, -2.0, -4.0],
            [-3.0, 0.5, 1.0, 1.5, 1.5, 1.0, 0.5, -3.0],
            [-3.0, 0.0, 1.5, 2.0, 2.0, 1.5, 0.0, -3.0],
            [-3.0, 0.5, 1.5, 2.0, 2.0, 1.5, 0.5, -3.0],
            [-3.0, 0.0, 1.0, 1.5, 1.5, 1.0, 0.0, -3.0],
            [-4.0, -2.0, 0.0, 0.0, 0.0, 0.0, -2.0, -4.0],
            [-5.0, -4.0, -3.0, -3.0, -3.0, -3.0, -4.0, -5.0],
        ]

        bishop_score = [
            [-2.0, -1.0, -1.0, -1.0, -1.0, -1.0, -1.0, -2.0],
            [-1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, -1.0],
            [-1.0, 0.0, 0.5, 1.0, 1.0, 0.5, 0.0, -1.0],
            [-1.0, 0.5, 0.5, 1.0, 1.0, 0.5, 0.5, -1.0],
            [-1.0, 0.0, 1.0, 1.0, 1.0, 1.0, 0.0, -1.0],
            [-1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, -1.0],
            [-1.0, 0.5, 0.0, 0.0, 0.0, 0.0, 0.5, -1.0],
            [-2.0, -1.0, -1.0, -1.0, -1.0, -1.0, -1.0, -2.0]
        ]

        rook_score = [
            [0.0, 0.0, 0.0, 0.5, 0.5, 0.0, 0.0, 0.0],
            [-0.5, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, -0.5],
            [-0.5, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, -0.5],
            [-0.5, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, -0.5],
            [-0.5, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, -0.5],
            [-0.5, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, -0.5],
            [0.5, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 0.5],
            [0.0, 0.0, 0.0, 0.5, 0.5, 0.0, 0.0, 0.0],
        ]

        queen_score = [
            [-2.0, -1.0, -1.0, -0.5, -0.5, -1.0, -1.0, -2.0],
            [-1, 0.0, 0.5, 0.0, 0.0, 0.0, 0.0, -1.0],
            [-1.0, 0.5, 0.5, 0.5, 0.5, 0.5, 0.0, -1.0],
            [0.0, 0.0, 0.5, 0.5, 0.5, 0.5, 0.0, -0.5],
            [-0.5, 0.0, 0.5, 0.5, 0.5, 0.5, 0.0, -0.5],
            [-1.0, 0.0, 0.5, 0.5, 0.5, 0.5, 0.0, -1.0],
            [-1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, -1.0],
            [-2.0, -1.0, -1.0, -0.5, -0.5, -1.0, -1.0, -2.0],
        ]

        king_score = [
            [2.0, 3.0, 1.0, 0.0, 0.0, 1.0, 3.0, 2.0],
            [2.0, 2.0, 0.0, 0.0, 0.0, 0.0, 2.0, 2.0],
            [-1.0, -2.0, -2.0, -2.0, -2.0, -2.0, -2.0, -1.0],
            [-2.0, -3.0, -3.0, -4.0, -4.0, -3.0, -3.0, -2.0],
            [-3.0, -4.0, -4.0, -5.0, -5.0, -4.0, -4.0, -3.0],
            [-3.0, -4.0, -4.0, -5.0, -5.0, -4.0, -4.0, -3.0],
            [-3.0, -4.0, -4.0, -5.0, -5.0, -4.0, -4.0, -3.0],
            [-3.0, -4.0, -4.0, -5.0, -5.0, -4.0, -4.0, -3.0],
        ]

        self.piece_values = {PieceName.PAWN: 10, PieceName.KNIGHT: 30, PieceName.BISHOP: 30, PieceName.ROOK: 50, PieceName.QUEEN: 90, PieceName.KING: 900}

        self.score_map = {PieceName.PAWN: pawn_score, PieceName.KNIGHT: knight_score, PieceName.BISHOP: bishop_score, PieceName.ROOK: rook_score,
                     PieceName.QUEEN: queen_score, PieceName.KING: king_score}

    def board_score(self, board: Board, colour_turn: PieceColour):
        white_score = 0
        black_score = 0
        if colour_turn == PieceColour.WHITE:
            opposition_colour = PieceColour.BLACK
        else:
            opposition_colour = PieceColour.WHITE

        for i in range(8):
            for j in range(8):
                piece = board.get_piece_by_position((i, j))

                if piece is not None and piece.name in self.score_map:
                    if piece.colour == PieceColour.BLACK:
                        black_score += self.piece_values[piece.name] + self.piece_values[piece.name] * self.score_map[piece.name][7 - i][j]
                    elif piece.colour == PieceColour.WHITE:
                        white_score += self.piece_values[piece.name] + self.piece_values[piece.name] * self.score_map[piece.name][i][j]

        king_pos = board.get_king_pos(opposition_colour)
        if board.check_if_king_is_in_check(opposition_colour, king_pos):
            checkmate = board.is_checkmate(opposition_colour)
            if checkmate:
                if opposition_colour == PieceColour.BLACK:
                    white_score += 100000
                else:
                    black_score += 100000
            else:
                if opposition_colour == PieceColour.BLACK:
                    white_score += 10000
                else:
                    black_score += 10000

        if colour_turn == PieceColour.BLACK:
            return black_score - white_score
        else:
            return white_score - black_score


    def best_move(self, board: Board, colour: PieceColour) -> Tuple[Tuple[int, int], Tuple[int, int]]:
        pieces = board.get_all_pieces_by_colour(colour)

        # filter out any pieces that don't have legal moves
        pieces_moves = self.all_pieces_with_moves(pieces, board)

        best_move = None
        best_score = -math.inf
        for (piece, move) in pieces_moves:
            piece_position = piece.current_position
            piece2 = board.get_piece_by_position((move[0], move[1]))
            captured_piece = None

            if piece2 is not None and (piece2.colour != colour or piece2.colour == colour):
                captured_piece = piece2

            board.move_piece(piece_position, move)

            current_score = self.board_score(board,colour)
            if current_score > best_score:
                best_score = current_score
                best_move = (piece_position, move)

            board.move_piece(move, piece_position)

            if captured_piece:
                board.place_piece_by_position(move, captured_piece)

        return best_move
