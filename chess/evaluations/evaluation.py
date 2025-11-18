from typing import Tuple

import pygame

from boards import Board
from models import PieceColour
from new_chess import draw_board
from pieces import Queen, King, Rook, Bishop, Pawn, Knight
from strategies import Strategy, RandomStrategy, OneStepAheadStrategy, MinMaxStrategy, LLMStrategy, LLMMinMaxStrategy


# END GAMES WITH EXPECTED MOVES
def get_checkmate_board_with_one_best_move_1() -> Tuple[Board, Tuple[Tuple[int, int], Tuple[int, int]]]:
    new_board = Board(new_game=False)

    # white pieces
    new_board.place_piece(Queen(colour=PieceColour.WHITE), "h4")
    new_board.place_piece(King(colour=PieceColour.WHITE), "g1")
    new_board.place_piece(Rook(colour=PieceColour.WHITE), "b1")
    new_board.place_piece(Rook(colour=PieceColour.WHITE), "d1")

    # black pieces
    new_board.place_piece(King(colour=PieceColour.BLACK), "c7")

    # best move
    best_move = Board.convert_position_to_coordinate("h4"), Board.convert_position_to_coordinate("c4")

    return new_board, best_move


def get_checkmate_board_with_one_best_move_2() -> Tuple[Board, Tuple[Tuple[int, int], Tuple[int, int]]]:
    new_board = Board(new_game=False)

    # white pieces
    new_board.place_piece(Rook(colour=PieceColour.WHITE), "f1")
    new_board.place_piece(King(colour=PieceColour.WHITE), "h1")
    new_board.place_piece(Bishop(colour=PieceColour.WHITE), "b2")

    # black pieces
    new_board.place_piece(Pawn(colour=PieceColour.BLACK), "f7")
    new_board.place_piece(Pawn(colour=PieceColour.BLACK), "h7")
    new_board.place_piece(Rook(colour=PieceColour.BLACK), "f8")
    new_board.place_piece(King(colour=PieceColour.BLACK), "g8")

    # best move
    best_move = Board.convert_position_to_coordinate("f1"), Board.convert_position_to_coordinate("g1")

    return new_board, best_move


def get_checkmate_board_with_one_best_move_3() -> Tuple[Board, Tuple[Tuple[int, int], Tuple[int, int]]]:
    new_board = Board(new_game=False)

    # white pieces
    new_board.place_piece(King(colour=PieceColour.WHITE), "g1")
    new_board.place_piece(Knight(colour=PieceColour.WHITE), "h6")

    # black pieces
    new_board.place_piece(King(colour=PieceColour.BLACK), "h8")
    new_board.place_piece(Pawn(colour=PieceColour.BLACK), "h7")
    new_board.place_piece(Pawn(colour=PieceColour.BLACK), "g7")
    new_board.place_piece(Rook(colour=PieceColour.BLACK), "g8")

    # best move
    best_move = Board.convert_position_to_coordinate("h6"), Board.convert_position_to_coordinate("f7")

    return new_board, best_move


def get_checkmate_board_with_one_best_move_4() -> Tuple[Board, Tuple[Tuple[int, int], Tuple[int, int]]]:
    new_board = Board(new_game=False)

    # white pieces
    new_board.place_piece(King(colour=PieceColour.WHITE), "g1")
    new_board.place_piece(Queen(colour=PieceColour.WHITE), "a4")

    # black pieces
    new_board.place_piece(King(colour=PieceColour.BLACK), "a8")
    new_board.place_piece(Pawn(colour=PieceColour.BLACK), "b7")
    new_board.place_piece(Pawn(colour=PieceColour.BLACK), "a7")

    # best move
    best_move = Board.convert_position_to_coordinate("a4"), Board.convert_position_to_coordinate("e8")

    return new_board, best_move


def get_checkmate_board_with_one_best_move_5() -> Tuple[Board, Tuple[Tuple[int, int], Tuple[int, int]]]:
    new_board = Board(new_game=False)

    # white pieces
    new_board.place_piece(King(colour=PieceColour.WHITE), "h1")
    new_board.place_piece(Bishop(colour=PieceColour.WHITE), "g2")
    new_board.place_piece(Rook(colour=PieceColour.WHITE), "a1")

    # black pieces
    new_board.place_piece(King(colour=PieceColour.BLACK), "a8")
    new_board.place_piece(Rook(colour=PieceColour.BLACK), "b8")
    new_board.place_piece(Pawn(colour=PieceColour.BLACK), "a6")
    new_board.place_piece(Pawn(colour=PieceColour.BLACK), "b7")

    # best move
    best_move = Board.convert_position_to_coordinate("a1"), Board.convert_position_to_coordinate("a6")

    return new_board, best_move

def get_checkmate_board_with_one_best_move_6() -> Tuple[Board, Tuple[Tuple[int, int], Tuple[int, int]]]:
    new_board = Board(new_game=False)

    # white pieces
    new_board.place_piece(King(colour=PieceColour.WHITE), "f6")
    new_board.place_piece(Rook(colour=PieceColour.WHITE), "h1")

    # black pieces
    new_board.place_piece(King(colour=PieceColour.BLACK), "f8")

    # best move
    best_move = Board.convert_position_to_coordinate("h1"), Board.convert_position_to_coordinate("h8")

    return new_board, best_move

def get_checkmate_board_with_one_best_move_7() -> Tuple[Board, Tuple[Tuple[int, int], Tuple[int, int]]]:
    new_board = Board(new_game=False)

    # white pieces
    new_board.place_piece(King(colour=PieceColour.WHITE), "g2")
    new_board.place_piece(Pawn(colour=PieceColour.WHITE), "g3")
    new_board.place_piece(Pawn(colour=PieceColour.WHITE), "f4")
    new_board.place_piece(Queen(colour=PieceColour.WHITE), "f6")

    # black pieces
    new_board.place_piece(King(colour=PieceColour.BLACK), "h5")
    new_board.place_piece(Pawn(colour=PieceColour.BLACK), "f5")
    new_board.place_piece(Queen(colour=PieceColour.BLACK), "g6")

    # best move
    best_move = Board.convert_position_to_coordinate("f6"), Board.convert_position_to_coordinate("h4")

    return new_board, best_move

def get_checkmate_board_with_one_best_move_8() -> Tuple[Board, Tuple[Tuple[int, int], Tuple[int, int]]]:
    new_board = Board(new_game=False)

    # white pieces
    new_board.place_piece(King(colour=PieceColour.WHITE), "g2")
    new_board.place_piece(Knight(colour=PieceColour.WHITE), "e5")
    new_board.place_piece(Queen(colour=PieceColour.WHITE), "g6")

    # black pieces
    new_board.place_piece(King(colour=PieceColour.BLACK), "h8")

    best_move = Board.convert_position_to_coordinate("e5"), Board.convert_position_to_coordinate("f7")

    return new_board, best_move

def get_checkmate_board_with_one_best_move_9() -> Tuple[Board, Tuple[Tuple[int, int], Tuple[int, int]]]:
    new_board = Board(new_game=False)

    # white pieces
    new_board.place_piece(King(colour=PieceColour.WHITE), "e1")
    new_board.place_piece(Queen(colour=PieceColour.WHITE), "b6")

    # black pieces
    new_board.place_piece(King(colour=PieceColour.BLACK), "e8")
    new_board.place_piece(Rook(colour=PieceColour.BLACK), "f8")
    new_board.place_piece(Rook(colour=PieceColour.BLACK), "d8")


    # best move
    best_move = Board.convert_position_to_coordinate("b6"), Board.convert_position_to_coordinate("e6")

    return new_board, best_move

def get_checkmate_board_with_one_best_move_10() -> Tuple[Board, Tuple[Tuple[int, int], Tuple[int, int]]]:
    new_board = Board(new_game=False)

    # white pieces
    new_board.place_piece(King(colour=PieceColour.WHITE), "h1")
    new_board.place_piece(Bishop(colour=PieceColour.WHITE), "e3")
    new_board.place_piece(Rook(colour=PieceColour.WHITE), "g1")

    # black pieces
    new_board.place_piece(King(colour=PieceColour.BLACK), "h8")
    new_board.place_piece(Pawn(colour=PieceColour.BLACK), "h7")


    # best move
    best_move = Board.convert_position_to_coordinate("e3"), Board.convert_position_to_coordinate("d4")

    return new_board, best_move


# END GAMES THAT END AFTER X EXPECTED MOVES
def get_checkmate_board_within_x_moves_1() -> Tuple[Board, int]:
    new_board = Board(new_game=False)

    # white pieces
    new_board.place_piece(King(colour=PieceColour.WHITE), "e1")
    new_board.place_piece(Queen(colour=PieceColour.WHITE), "h3")
    #
    # # black pieces
    new_board.place_piece(King(colour=PieceColour.BLACK), "b8")
    new_board.place_piece(Rook(colour=PieceColour.BLACK), "d6")
    new_board.place_piece(Pawn(colour=PieceColour.BLACK), "c7")
    new_board.place_piece(Pawn(colour=PieceColour.BLACK), "b7")
    new_board.place_piece(Pawn(colour=PieceColour.BLACK), "a7")

    return new_board, 2


def get_checkmate_board_within_x_moves_2() -> Tuple[Board, int]:
    new_board = Board(new_game=False)

    # white pieces
    new_board.place_piece(King(colour=PieceColour.WHITE), "e1")
    new_board.place_piece(Rook(colour=PieceColour.WHITE), "a5")
    new_board.place_piece(Rook(colour=PieceColour.WHITE), "h6")

    # black pieces
    new_board.place_piece(King(colour=PieceColour.BLACK), "e7")

    return new_board, 2

def get_checkmate_board_within_x_moves_3() -> Tuple[Board, int]:
    new_board = Board(new_game=False)

    # white pieces
    new_board.place_piece(King(colour=PieceColour.WHITE), "e1")
    new_board.place_piece(Queen(colour=PieceColour.WHITE), "h4")
    new_board.place_piece(Rook(colour=PieceColour.WHITE), "f6")

    # black pieces
    new_board.place_piece(King(colour=PieceColour.BLACK), "e5")
    new_board.place_piece(Pawn(colour=PieceColour.BLACK), "c6")
    new_board.place_piece(Pawn(colour=PieceColour.BLACK), "c5")

    return new_board, 2


def get_checkmate_board_within_x_moves_4() -> Tuple[Board, int]:
    new_board = Board(new_game=False)

    # white pieces
    new_board.place_piece(King(colour=PieceColour.WHITE), "e1")
    new_board.place_piece(Queen(colour=PieceColour.WHITE), "a3")
    new_board.place_piece(Rook(colour=PieceColour.WHITE), "a1")

    # black pieces
    new_board.place_piece(King(colour=PieceColour.BLACK), "e8")

    return new_board, 3


def get_checkmate_board_within_x_moves_5() -> Tuple[Board, int]:
    new_board = Board(new_game=False)

    # white pieces
    new_board.place_piece(King(colour=PieceColour.WHITE), "g1")
    new_board.place_piece(Queen(colour=PieceColour.WHITE), "d1")
    new_board.place_piece(Bishop(colour=PieceColour.WHITE), "c3")
    new_board.place_piece(Rook(colour=PieceColour.WHITE), "f1")

    # black pieces
    new_board.place_piece(King(colour=PieceColour.BLACK), "g8")
    new_board.place_piece(Rook(colour=PieceColour.BLACK), "h8")

    return new_board, 2


def get_checkmate_board_within_x_moves_6() -> Tuple[Board, int]:
    new_board = Board(new_game=False)

    # white pieces
    new_board.place_piece(King(colour=PieceColour.WHITE), "e1")
    new_board.place_piece(Queen(colour=PieceColour.WHITE), "d5")
    new_board.place_piece(Rook(colour=PieceColour.WHITE), "a1")

    # black pieces
    new_board.place_piece(King(colour=PieceColour.BLACK), "e8")

    return new_board, 2


def get_checkmate_board_within_x_moves_7() -> Tuple[Board, int]:
    new_board = Board(new_game=False)

    # white pieces
    new_board.place_piece(King(colour=PieceColour.WHITE), "e1")
    new_board.place_piece(Queen(colour=PieceColour.WHITE), "e5")
    new_board.place_piece(Rook(colour=PieceColour.WHITE), "a1")

    # black pieces
    new_board.place_piece(King(colour=PieceColour.BLACK), "f7")
    new_board.place_piece(Rook(colour=PieceColour.BLACK), "h8")

    return new_board, 3


def get_checkmate_board_within_x_moves_8() -> Tuple[Board, int]:
    new_board = Board(new_game=False)

    # white pieces
    new_board.place_piece(King(colour=PieceColour.WHITE), "g1")
    new_board.place_piece(Queen(colour=PieceColour.WHITE), "e5")
    new_board.place_piece(Rook(colour=PieceColour.WHITE), "a1")

    # black pieces
    new_board.place_piece(King(colour=PieceColour.BLACK), "g8")

    return new_board, 2


def get_checkmate_board_within_x_moves_9() -> Tuple[Board, int]:
    new_board = Board(new_game=False)

    # white pieces
    new_board.place_piece(King(colour=PieceColour.WHITE), "e1")
    new_board.place_piece(Queen(colour=PieceColour.WHITE), "d5")
    new_board.place_piece(Bishop(colour=PieceColour.WHITE), "d4")

    # black pieces
    new_board.place_piece(King(colour=PieceColour.BLACK), "e8")
    new_board.place_piece(Pawn(colour=PieceColour.BLACK), "c7")

    return new_board, 3


def get_checkmate_board_within_x_moves_10() -> Tuple[Board, int]:
    new_board = Board(new_game=False)

    # white pieces
    new_board.place_piece(King(colour=PieceColour.WHITE), "e1")
    new_board.place_piece(Knight(colour=PieceColour.WHITE), "h6")
    new_board.place_piece(Queen(colour=PieceColour.WHITE), "e6")

    # black pieces
    new_board.place_piece(King(colour=PieceColour.BLACK), "h8")
    new_board.place_piece(Pawn(colour=PieceColour.BLACK), "f7")
    new_board.place_piece(Pawn(colour=PieceColour.BLACK), "g7")
    new_board.place_piece(Pawn(colour=PieceColour.BLACK), "h7")
    new_board.place_piece(Rook(colour=PieceColour.BLACK), "a8")

    return new_board, 3


def get_checkmate_board_within_x_moves_11() -> Tuple[Board, int]:
    new_board = Board(new_game=False)

    # white pieces
    new_board.place_piece(King(colour=PieceColour.WHITE), "e1")
    new_board.place_piece(Bishop(colour=PieceColour.WHITE), "f6")
    new_board.place_piece(Bishop(colour=PieceColour.WHITE), "d3")
    new_board.place_piece(Rook(colour=PieceColour.WHITE), "a7")

    # black pieces
    new_board.place_piece(King(colour=PieceColour.BLACK), "g8")
    new_board.place_piece(Pawn(colour=PieceColour.BLACK), "h7")

    return new_board, 2

def get_checkmate_board_within_x_moves_12() -> Tuple[Board, int]:
    new_board = Board(new_game=False)

    # white pieces
    new_board.place_piece(King(colour=PieceColour.WHITE), "d3")
    new_board.place_piece(Queen(colour=PieceColour.WHITE), "d1")
    new_board.place_piece(Rook(colour=PieceColour.WHITE), "a1")
    new_board.place_piece(Rook(colour=PieceColour.WHITE), "h1")

    # black pieces
    new_board.place_piece(King(colour=PieceColour.BLACK), "g8")
    new_board.place_piece(Rook(colour=PieceColour.BLACK), "h8")

    return new_board, 3

def get_checkmate_board_within_x_moves_13() -> Tuple[Board, int]:
    new_board = Board(new_game=False)

    # white pieces
    new_board.place_piece(King(colour=PieceColour.WHITE), "c8")
    new_board.place_piece(Pawn(colour=PieceColour.WHITE), "b6")
    new_board.place_piece(Rook(colour=PieceColour.WHITE), "a1")

    # black pieces
    new_board.place_piece(King(colour=PieceColour.BLACK), "a8")
    new_board.place_piece(Bishop(colour=PieceColour.BLACK), "b8")
    new_board.place_piece(Pawn(colour=PieceColour.BLACK), "a7")
    new_board.place_piece(Pawn(colour=PieceColour.BLACK), "b7")

    return new_board, 2

def get_checkmate_board_within_x_moves_14() -> Tuple[Board, int]:
    new_board = Board(new_game=False)

    # white pieces
    new_board.place_piece(King(colour=PieceColour.WHITE), "a6")
    new_board.place_piece(Bishop(colour=PieceColour.WHITE), "f8")
    new_board.place_piece(Bishop(colour=PieceColour.WHITE), "b1")
    new_board.place_piece(Rook(colour=PieceColour.WHITE), "h3")

    # black pieces
    new_board.place_piece(King(colour=PieceColour.BLACK), "a4")
    new_board.place_piece(Pawn(colour=PieceColour.BLACK), "b4")
    new_board.place_piece(Pawn(colour=PieceColour.BLACK), "c4")

    return new_board, 2

def get_checkmate_board_within_x_moves_15() -> Tuple[Board, int]:
    new_board = Board(new_game=False)

    # white pieces
    new_board.place_piece(King(colour=PieceColour.WHITE), "e2")
    new_board.place_piece(Knight(colour=PieceColour.WHITE), "g8")
    new_board.place_piece(Knight(colour=PieceColour.WHITE), "f6")
    new_board.place_piece(Rook(colour=PieceColour.WHITE), "d4")
    new_board.place_piece(Pawn(colour=PieceColour.WHITE), "b4")
    new_board.place_piece(Queen(colour=PieceColour.WHITE), "g1")

    # black pieces
    new_board.place_piece(King(colour=PieceColour.BLACK), "e5")
    new_board.place_piece(Pawn(colour=PieceColour.BLACK), "b5")
    new_board.place_piece(Pawn(colour=PieceColour.BLACK), "e6")
    new_board.place_piece(Pawn(colour=PieceColour.BLACK), "f5")
    new_board.place_piece(Bishop(colour=PieceColour.BLACK), "h6")
    new_board.place_piece(Bishop(colour=PieceColour.BLACK), "c8")
    new_board.place_piece(Rook(colour=PieceColour.BLACK), "b6")

    return new_board, 2

def get_checkmate_board_within_x_moves_16() -> Tuple[Board, int]:
    new_board = Board(new_game=False)

    # white pieces
    new_board.place_piece(King(colour=PieceColour.WHITE), "b3")
    new_board.place_piece(Pawn(colour=PieceColour.WHITE), "d5")
    new_board.place_piece(Bishop(colour=PieceColour.WHITE), "e4")
    new_board.place_piece(Knight(colour=PieceColour.WHITE), "g3")
    new_board.place_piece(Rook(colour=PieceColour.WHITE), "f2")
    new_board.place_piece(Queen(colour=PieceColour.WHITE), "a6")

    # black pieces
    new_board.place_piece(King(colour=PieceColour.BLACK), "d4")
    new_board.place_piece(Pawn(colour=PieceColour.BLACK), "b4")
    new_board.place_piece(Pawn(colour=PieceColour.BLACK), "a7")
    new_board.place_piece(Pawn(colour=PieceColour.BLACK), "f7")

    return new_board, 2

def get_checkmate_board_within_x_moves_17() -> Tuple[Board, int]:
    new_board = Board(new_game=False)

    # white pieces
    new_board.place_piece(King(colour=PieceColour.WHITE), "e1")
    new_board.place_piece(Bishop(colour=PieceColour.WHITE), "b8")
    new_board.place_piece(Bishop(colour=PieceColour.WHITE), "g8")
    new_board.place_piece(Bishop(colour=PieceColour.WHITE), "g3")
    new_board.place_piece(Rook(colour=PieceColour.WHITE), "a6")
    new_board.place_piece(Rook(colour=PieceColour.WHITE), "g7")
    new_board.place_piece(Queen(colour=PieceColour.WHITE), "d3")
    new_board.place_piece(Queen(colour=PieceColour.WHITE), "h6")


    # black pieces
    new_board.place_piece(King(colour=PieceColour.BLACK), "e7")
    new_board.place_piece(Pawn(colour=PieceColour.BLACK), "e2")
    new_board.place_piece(Pawn(colour=PieceColour.BLACK), "c5")
    new_board.place_piece(Knight(colour=PieceColour.BLACK), "c7")
    new_board.place_piece(Knight(colour=PieceColour.BLACK), "f6")
    new_board.place_piece(Bishop(colour=PieceColour.BLACK), "c6")
    new_board.place_piece(Rook(colour=PieceColour.BLACK), "e5")
    new_board.place_piece(Queen(colour=PieceColour.BLACK), "e8")

    return new_board, 2

def get_checkmate_board_within_x_moves_18() -> Tuple[Board, int]:
    new_board = Board(new_game=False)

    # white pieces
    new_board.place_piece(King(colour=PieceColour.WHITE), "b4")
    new_board.place_piece(Pawn(colour=PieceColour.WHITE), "c3")
    new_board.place_piece(Knight(colour=PieceColour.WHITE), "a2")
    new_board.place_piece(Bishop(colour=PieceColour.WHITE), "d5")
    new_board.place_piece(Queen(colour=PieceColour.WHITE), "c6")

    # black pieces
    new_board.place_piece(King(colour=PieceColour.BLACK), "b2")

    return new_board, 3

def get_checkmate_board_within_x_moves_19() -> Tuple[Board, int]:
    new_board = Board(new_game=False)

    # white pieces
    new_board.place_piece(King(colour=PieceColour.WHITE), "h1")
    new_board.place_piece(Pawn(colour=PieceColour.WHITE), "h2")
    new_board.place_piece(Bishop(colour=PieceColour.WHITE), "e5")
    new_board.place_piece(Rook(colour=PieceColour.WHITE), "f6")

    # black pieces
    new_board.place_piece(King(colour=PieceColour.BLACK), "h8")
    new_board.place_piece(Pawn(colour=PieceColour.BLACK), "h7")
    new_board.place_piece(Pawn(colour=PieceColour.BLACK), "f7")
    new_board.place_piece(Rook(colour=PieceColour.BLACK), "g8")
    new_board.place_piece(Rook(colour=PieceColour.BLACK), "a8")

    return new_board, 3

def get_checkmate_board_within_x_moves_20() -> Tuple[Board, int]:
    new_board = Board(new_game=False)

    # white pieces
    new_board.place_piece(King(colour=PieceColour.WHITE), "d7")
    new_board.place_piece(Knight(colour=PieceColour.WHITE), "a6")
    new_board.place_piece(Bishop(colour=PieceColour.WHITE), "h1")

    # black pieces
    new_board.place_piece(King(colour=PieceColour.BLACK), "a8")
    new_board.place_piece(Pawn(colour=PieceColour.BLACK), "a7")
    new_board.place_piece(Pawn(colour=PieceColour.BLACK), "b7")

    return new_board, 3

def evaluation_only_one_correct_move_off_checkmate(strategy: Strategy, board: Board, colour_turn: PieceColour,
                                                   expected_move: Tuple[Tuple[int, int], Tuple[int, int]], debug: bool = True):
    best_move = strategy.best_move(board, colour_turn)
    if debug:
        board.move_piece(best_move[0],best_move[1])
        display_board(board)
        input("Click enter to see next move (enter): ")
        pygame.time.delay(1000)
    assert best_move == expected_move, f'Strategy did not output best move. Expected: {expected_move} Actual: {best_move}'


def evaluation_multiple_moves_off_checkmate(strategy: Strategy, board: Board, colour_turn: PieceColour,
                                            expected_moves_limit: int, debug: bool = True):
    opposition_colour = PieceColour.WHITE if colour_turn == PieceColour.BLACK else PieceColour.BLACK
    opposition_strategy = RandomStrategy()

    successful_checkmate = False

    for move_count in range(expected_moves_limit):
        (initial_pos, moved_pos) = strategy.best_move(board, colour_turn)
        board.move_piece(initial_pos, moved_pos)

        if debug:
            display_board(board)
            input("Click enter to see next move (enter): ")

        if board.is_checkmate(opposition_colour):
            king_pos = board.get_king_pos(opposition_colour)
            king = board.grid[king_pos[0]][king_pos[1]]
            possible_moves_for_king = king.legal_moves(board)
            if not possible_moves_for_king and not board.check_if_king_is_in_check(opposition_colour, king_pos):
                print("Stalemate")
                successful_checkmate = False
                break

            successful_checkmate = True
            break

        # random move done replicating the opposition
        (initial_pos, moved_pos) = opposition_strategy.best_move(board, opposition_colour)
        board.move_piece(initial_pos, moved_pos)

        if debug:
            display_board(board)
            pygame.time.delay(1000)

    assert successful_checkmate, f'Strategy did not checkmate within {expected_moves_limit}'


def display_board(board):
    screen.blit(board_background, (0, 0))
    draw_board(board, screen)
    pygame.display.update()


if __name__ == '__main__':
    pygame.init()
    screen = pygame.display.set_mode((480, 480))
    board_background = pygame.image.load("assets/chessboard.png")

    # one_move_end_games = [
    #     get_checkmate_board_with_one_best_move_1(),
    #     get_checkmate_board_with_one_best_move_2(),
    #     get_checkmate_board_with_one_best_move_3(),
    #     get_checkmate_board_with_one_best_move_4(),
    #     get_checkmate_board_with_one_best_move_5(),
    #     get_checkmate_board_with_one_best_move_6(),
    #     get_checkmate_board_with_one_best_move_7(),
    #     get_checkmate_board_with_one_best_move_8(),
    #     get_checkmate_board_with_one_best_move_9(),
    #     get_checkmate_board_with_one_best_move_10()
    # ]

            # 4, 10, 19 and 20 works on depth of 5, everything else works on depth of 3
    multiple_move_end_games = [
            get_checkmate_board_within_x_moves_1(),
            get_checkmate_board_within_x_moves_2(),
            get_checkmate_board_within_x_moves_3(),
            get_checkmate_board_within_x_moves_4(),
            get_checkmate_board_within_x_moves_5(),
            get_checkmate_board_within_x_moves_6(),
            get_checkmate_board_within_x_moves_7(),
            get_checkmate_board_within_x_moves_8(),
            get_checkmate_board_within_x_moves_9(),
            get_checkmate_board_within_x_moves_10(),
            get_checkmate_board_within_x_moves_11(),
            get_checkmate_board_within_x_moves_12(),
            get_checkmate_board_within_x_moves_13(),
            get_checkmate_board_within_x_moves_14(),
            get_checkmate_board_within_x_moves_15(),
            get_checkmate_board_within_x_moves_16(),
            get_checkmate_board_within_x_moves_17(),
            get_checkmate_board_within_x_moves_18(),
            get_checkmate_board_within_x_moves_19(),
            get_checkmate_board_within_x_moves_20()
        ]

    strat = LLMMinMaxStrategy()
    turn = PieceColour.WHITE
    Pygame = False

    if Pygame:
        running = True
        current_game = 0

        # while running and current_game < len(one_move_end_games):
        #     for event in pygame.event.get():
        #         if event.type == pygame.QUIT:
        #             running = False
        #
        #     print(f"Running end game {current_game + 1}")
        #
        #     b, expected = one_move_end_games[current_game]
        #     b.set_everything_as_moved()
        #     display_board(b)
        #     pygame.time.delay(1000)
        #     success = True
        #
        #     try:
        #         evaluation_only_one_correct_move_off_checkmate(strat, b, turn, expected, debug=True)
        #     except Exception as e:
        #         success = False
        #     if success:
        #         print(f"End game {current_game + 1} successful")
        #     else:
        #         print(f"End game {current_game + 1} failed")
        #
        #     current_game += 1

        while running and current_game < len(multiple_move_end_games):
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

            b, limit = multiple_move_end_games[current_game]
            b.set_everything_as_moved()

            display_board(b)
            pygame.time.delay(1000)


            print(f"Running end game {current_game + 1}")

            try:
                evaluation_multiple_moves_off_checkmate(strat, b, turn, limit, debug=True)
                print(f"End game {current_game + 1} successful")
            except Exception as e:
                print(f"End game {current_game + 1} failed: {str(e)}")

            current_game += 1

        pygame.quit()

    else:
        # for idx, end_game in enumerate(one_move_end_games):
        #     print(f"Running end game {idx + 1}")
        #     b, expected = end_game[0], end_game[1]
        #     b.set_everything_as_moved()
        #     success = True
        #
        #     try:
        #         evaluation_only_one_correct_move_off_checkmate(strat, b, turn, expected, debug=False)
        #     except Exception as e:
        #         success = False
        #     if success:
        #         print(f"End game {idx + 1} successful")
        #     else:
        #         print(f"End game {idx + 1} failed")

        for idx, end_game in enumerate(multiple_move_end_games):
            print(f"Running end game {idx + 1}")
            b, limit = end_game[0], end_game[1]
            b.set_everything_as_moved()
            success = True
            try:
                evaluation_multiple_moves_off_checkmate(strat, b, turn, limit, debug=False)
            except Exception as e:
                success = False
            if success:
                print(f"End game {idx + 1} successful")
            else:
                print(f"End game {idx + 1} failed")
