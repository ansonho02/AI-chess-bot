from boards import Board
from models import PieceColour
from pieces import Queen, King, Rook, Bishop, Pawn, Knight
from strategies import Strategy, RandomStrategy, OneStepAheadStrategy, MinMaxStrategy, LLMStrategy, LLMMinMaxStrategy


def get_board() -> Board:
    new_board = Board(new_game=False)

    # white pieces
    new_board.place_piece(Pawn(colour=PieceColour.WHITE), "a2")
    new_board.place_piece(Pawn(colour=PieceColour.WHITE), "b2")
    new_board.place_piece(Pawn(colour=PieceColour.WHITE), "c2")
    new_board.place_piece(Pawn(colour=PieceColour.WHITE), "d2")
    new_board.place_piece(Pawn(colour=PieceColour.WHITE), "f2")
    new_board.place_piece(Pawn(colour=PieceColour.WHITE), "f2")
    new_board.place_piece(Pawn(colour=PieceColour.WHITE), "g2")
    new_board.place_piece(Pawn(colour=PieceColour.WHITE), "h2")

    new_board.place_piece(Pawn(colour=PieceColour.WHITE), "e4")
    new_board.set_position_as_moved("e4")

    new_board.place_piece(Queen(colour=PieceColour.WHITE), "c7")
    new_board.set_position_as_moved("c7")

    new_board.place_piece(Rook(colour=PieceColour.WHITE), "a1")
    new_board.place_piece(Knight(colour=PieceColour.WHITE), "b1")
    new_board.place_piece(Bishop(colour=PieceColour.WHITE), "c1")
    new_board.place_piece(King(colour=PieceColour.WHITE), "e1")
    new_board.place_piece(Knight(colour=PieceColour.WHITE), "f1")
    new_board.place_piece(Bishop(colour=PieceColour.WHITE), "g1")
    new_board.place_piece(Rook(colour=PieceColour.WHITE), "h1")

    # black pieces
    new_board.place_piece(Pawn(colour=PieceColour.BLACK), "a7")
    new_board.place_piece(Pawn(colour=PieceColour.BLACK), "c5")
    new_board.set_position_as_moved("c5")
    new_board.place_piece(Pawn(colour=PieceColour.BLACK), "d5")
    new_board.set_position_as_moved("d5")
    new_board.place_piece(Pawn(colour=PieceColour.BLACK), "e7")
    new_board.place_piece(Pawn(colour=PieceColour.BLACK), "f6")
    new_board.set_position_as_moved("f6")
    new_board.place_piece(Pawn(colour=PieceColour.BLACK), "g7")
    new_board.place_piece(Pawn(colour=PieceColour.BLACK), "h7")

    new_board.place_piece(Rook(colour=PieceColour.BLACK), "a8")
    new_board.place_piece(Knight(colour=PieceColour.BLACK), "b8")
    new_board.place_piece(Bishop(colour=PieceColour.BLACK), "e6")
    new_board.set_position_as_moved("e6")
    new_board.place_piece(Queen(colour=PieceColour.BLACK), "d7")
    new_board.set_position_as_moved("d7")
    new_board.place_piece(King(colour=PieceColour.BLACK), "e8")
    new_board.place_piece(Knight(colour=PieceColour.BLACK), "f8")
    new_board.place_piece(Bishop(colour=PieceColour.BLACK), "g8")
    new_board.place_piece(Rook(colour=PieceColour.BLACK), "h8")

    return new_board


if __name__ == '__main__':
    strategy = LLMMinMaxStrategy()
    b = get_board()
    success = True
    (start, end) = strategy.best_move(b, PieceColour.BLACK)
    print(f"{Board.convert_coordinate_to_position(start)} to {Board.convert_coordinate_to_position(end)}")


