import math
from typing import Tuple

from boards import Board
from models import PieceColour, PieceName
from strategies import OneStepAheadStrategy
from strategies.strategy import Strategy


class MinMaxStrategy(Strategy):
    def __init__(self, top_moves):
        self.pruned_branches = 0
        self.total_branches = 0
        self.depth = 5
        self.top_moves = top_moves

    def minmax(self, board, depth, colour, alpha, beta, maximizing, moves, choose_move=True):
        opposition_colour = PieceColour.WHITE
        if colour == PieceColour.WHITE:
            opposition_colour = PieceColour.BLACK

        if choose_move:
            if depth == 0 or board.is_checkmate(opposition_colour) and colour == PieceColour.BLACK:
                strategy = OneStepAheadStrategy()
                return None, strategy.board_score(board, opposition_colour), moves

            if board.is_stalemate(colour):
                return None, -math.inf, moves

            if maximizing:
                best_score = -math.inf
                best_move = None
                best_trial_moves = None

                for (piece, move) in self.top_moves:
                    self.total_branches += 1
                    piece_position = piece.current_position
                    piece2 = board.get_piece_by_position((move[0], move[1]))
                    captured_piece = None

                    if piece2 is not None and (piece2.colour != colour):
                            captured_piece = piece2
                    original_moved_piece = piece.moved
                    piece_move, piece2_move = board.move_piece(piece_position, move)

                    _, current_score, new_moves = self.minmax(board, depth - 1, opposition_colour, alpha, beta, False,
                                                              moves + [(piece, piece_position, move)])
                    if current_score > best_score:
                        best_score = current_score
                        best_move = (piece_position, move)
                        best_trial_moves = new_moves

                    if piece2_move:
                        # we know it is castle, undo castle here
                        original, new = piece_move
                        board.move_piece(new, original)
                        original2, new2 = piece2_move
                        board.move_piece(new2, original2)
                        piece.moved = False
                        piece2.moved = False

                    else:
                        board.move_piece(move, piece_position)
                        piece.moved = original_moved_piece

                    if captured_piece:
                        board.place_piece_by_position(move, captured_piece)

                    alpha = max(alpha, best_score)
                    if beta <= alpha:
                        break

                return best_move, best_score, best_trial_moves

            else:
                best_score = math.inf
                best_move = None
                best_trial_moves = None

                for (piece, move) in self.top_moves:
                    self.total_branches += 1
                    piece_position = piece.current_position
                    piece2 = board.get_piece_by_position(move)
                    captured_piece = None

                    if piece2 is not None and (piece2.colour != colour):
                        captured_piece = piece2
                    original_moved_piece = piece.moved
                    piece_move, piece2_move = board.move_piece(piece_position, move)

                    current_move, current_score, new_moves = self.minmax(board, depth - 1, opposition_colour, alpha, beta, True,
                                                                         moves + [(piece, piece_position, move)])

                    if current_score < best_score:
                        best_score = current_score
                        best_move = (piece_position, move)
                        best_trial_moves = new_moves

                    if piece2_move:
                        # we know it is castle, undo castle here
                        original, new = piece_move
                        board.move_piece(new, original)
                        original2, new2 = piece2_move
                        board.move_piece(new2, original2)
                        piece.moved = False
                        piece2.moved = False
                    else:
                        board.move_piece(move, piece_position)
                        piece.moved = original_moved_piece

                    if captured_piece:
                        board.place_piece_by_position(move, captured_piece)

                    beta = min(beta, best_score)
                    if beta <= alpha:
                        break

                return best_move, best_score, best_trial_moves

        else:
            if depth == 0 or board.is_checkmate(opposition_colour) and colour == PieceColour.BLACK:
                strategy = OneStepAheadStrategy()
                return None, strategy.board_score(board, opposition_colour), moves

            if board.is_stalemate(colour):
                return None, -math.inf, moves

            pieces = board.get_all_pieces_by_colour(colour)
            pieces_moves = self.all_pieces_with_moves(pieces, board)

            if maximizing:
                best_score = -math.inf
                best_move = None
                best_trial_moves = None

                for (piece, move) in pieces_moves:
                    self.total_branches += 1
                    piece_position = piece.current_position
                    piece2 = board.get_piece_by_position((move[0], move[1]))
                    captured_piece = None

                    if piece2 is not None and (piece2.colour != colour):
                            captured_piece = piece2
                    original_moved_piece = piece.moved
                    piece_move, piece2_move = board.move_piece(piece_position, move)

                    _, current_score, new_moves = self.minmax(board, depth - 1, opposition_colour, alpha, beta, False,
                                                              moves + [(piece, piece_position, move)])
                    if current_score > best_score:
                        best_score = current_score
                        best_move = (piece_position, move)
                        best_trial_moves = new_moves

                    if piece2_move:
                        # we know it is castle, undo castle here
                        original, new = piece_move
                        board.move_piece(new, original)
                        original2, new2 = piece2_move
                        board.move_piece(new2, original2)
                        piece.moved = False
                        piece2.moved = False
                    else:
                        board.move_piece(move, piece_position)
                        piece.moved = original_moved_piece

                    if captured_piece:
                        board.place_piece_by_position(move, captured_piece)

                    alpha = max(alpha, best_score)
                    if beta <= alpha:
                        self.pruned_branches += len(pieces_moves) - (pieces_moves.index((piece, move)) + 1)
                        break

                return best_move, best_score, best_trial_moves

            else:
                best_score = math.inf
                best_move = None
                best_trial_moves = None

                for (piece, move) in pieces_moves:
                    self.total_branches += 1
                    piece_position = piece.current_position
                    piece2 = board.get_piece_by_position(move)
                    captured_piece = None

                    if piece2 is not None and (piece2.colour != colour):
                        captured_piece = piece2
                    original_moved_piece = piece.moved

                    piece_move, piece2_move = board.move_piece(piece_position, move)

                    current_move, current_score, new_moves = self.minmax(board, depth - 1, opposition_colour, alpha, beta, True,
                                                                         moves + [(piece, piece_position, move)])

                    if current_score < best_score:
                        best_score = current_score
                        best_move = (piece_position, move)
                        best_trial_moves = new_moves

                    if piece2_move:
                        # we know it is castle, undo castle here
                        original, new = piece_move
                        board.move_piece(new, original)
                        original2, new2 = piece2_move
                        board.move_piece(new2, original2)
                        piece.moved = False
                        piece2.moved = False
                    else:
                        board.move_piece(move, piece_position)
                        piece.moved = original_moved_piece

                    if captured_piece:
                        board.place_piece_by_position(move, captured_piece)

                    beta = min(beta, best_score)
                    if beta <= alpha:
                        self.pruned_branches += len(pieces_moves) - (pieces_moves.index((piece, move)) + 1)
                        break

                return best_move, best_score, best_trial_moves

    def best_move(self, board: Board, colour: PieceColour) -> Tuple[Tuple[int, int], Tuple[int, int]]:
        self.total_branches = 0
        self.pruned_branches = 0

        best_move, best_score, best_trial_moves = self.minmax(board, self.depth, colour, -math.inf, math.inf, True, [])
        print(f"Total branches evaluated: {self.total_branches}")
        print(f"Branches pruned: {self.pruned_branches}")
        return best_move
