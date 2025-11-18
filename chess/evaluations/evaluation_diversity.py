from typing import Tuple

from boards import Board
from models import PieceColour
from pieces import Queen, King, Rook, Bishop, Pawn, Knight
from strategies import Strategy, RandomStrategy, OneStepAheadStrategy, MinMaxStrategy, LLMStrategy, LLMMinMaxStrategy

# Random Boards
def board_1():
    new_board = Board(new_game=False)

    # White pieces
    new_board.place_piece(King(colour=PieceColour.WHITE), "e1")
    new_board.place_piece(Queen(colour=PieceColour.WHITE), "d5")
    new_board.place_piece(Bishop(colour=PieceColour.WHITE), "d3")
    new_board.place_piece(Knight(colour=PieceColour.WHITE), "c6")
    new_board.place_piece(Rook(colour=PieceColour.WHITE), "h3")

    # Black pieces
    new_board.place_piece(King(colour=PieceColour.BLACK), "g8")
    new_board.place_piece(Pawn(colour=PieceColour.BLACK), "f7")
    new_board.place_piece(Pawn(colour=PieceColour.BLACK), "g7")
    new_board.place_piece(Pawn(colour=PieceColour.BLACK), "h7")

    return new_board

def board_2():
    new_board = Board(new_game=False)

    # white pieces
    new_board.place_piece(King(colour=PieceColour.WHITE), "c1")
    new_board.place_piece(Pawn(colour=PieceColour.WHITE), "a2")
    new_board.place_piece(Pawn(colour=PieceColour.WHITE), "b2")
    new_board.place_piece(Pawn(colour=PieceColour.WHITE), "c2")
    new_board.place_piece(Pawn(colour=PieceColour.WHITE), "e4")
    new_board.place_piece(Knight(colour=PieceColour.WHITE), "c3")
    new_board.place_piece(Knight(colour=PieceColour.WHITE), "d4")
    new_board.place_piece(Bishop(colour=PieceColour.WHITE), "f1")
    new_board.place_piece(Rook(colour=PieceColour.WHITE), "h1")

    # black pieces
    new_board.place_piece(King(colour=PieceColour.BLACK), "e7")
    new_board.place_piece(Pawn(colour=PieceColour.BLACK), "e6")
    new_board.place_piece(Pawn(colour=PieceColour.BLACK), "d6")
    new_board.place_piece(Pawn(colour=PieceColour.BLACK), "f7")
    new_board.place_piece(Pawn(colour=PieceColour.BLACK), "a6")
    new_board.place_piece(Bishop(colour=PieceColour.BLACK), "c8")
    new_board.place_piece(Rook(colour=PieceColour.BLACK), "a8")
    new_board.place_piece(Knight(colour=PieceColour.BLACK), "e5")
    new_board.place_piece(Knight(colour=PieceColour.BLACK), "g4")

    return new_board

def board_3():
    new_board = Board(new_game=False)

    # white pieces
    new_board.place_piece(King(colour=PieceColour.WHITE), "c4")
    new_board.place_piece(Pawn(colour=PieceColour.WHITE), "b2")
    new_board.place_piece(Knight(colour=PieceColour.WHITE), "a1")
    new_board.place_piece(Bishop(colour=PieceColour.WHITE), "a3")
    new_board.place_piece(Knight(colour=PieceColour.WHITE), "e7")

    # black pieces
    new_board.place_piece(King(colour=PieceColour.BLACK), "e4")
    new_board.place_piece(Pawn(colour=PieceColour.BLACK), "a7")
    new_board.place_piece(Pawn(colour=PieceColour.BLACK), "b6")
    new_board.place_piece(Bishop(colour=PieceColour.BLACK), "b8")
    new_board.place_piece(Knight(colour=PieceColour.BLACK), "d8")
    new_board.place_piece(Rook(colour=PieceColour.BLACK), "e8")

    return new_board

if __name__ == '__main__':
    random_boards = [
        board_1(),
        board_2(),
        board_3(),
    ]
    strategy = MinMaxStrategy(top_moves=False)
    colour_turn = PieceColour.WHITE


    for idx in range(len(random_boards)):
        print(f"Running Board {idx+1}")
        board = random_boards[idx]
        outputted_moves = []
        diversity_score = 0

        for count in range(10):
            best_move = strategy.best_move(board, colour_turn)
            if best_move not in outputted_moves:
                diversity_score += 1

            outputted_moves.append(best_move)

        print("Diversity score =", diversity_score)



