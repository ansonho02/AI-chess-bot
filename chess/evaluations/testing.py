from models import PieceColour
from pieces import Queen, King, Rook, Pawn, Bishop, Knight
from strategies import OneStepAheadStrategy
from boards import Board

# Board Score Tests

def board_score_test_1():
    new_board_1 = Board(new_game=False)

    # white pieces
    new_board_1.place_piece(Knight(colour=PieceColour.WHITE), "e5")
    new_board_1.place_piece(Knight(colour=PieceColour.WHITE), "d5")
    new_board_1.place_piece(King(colour=PieceColour.WHITE), "g1")
    new_board_1.place_piece(Bishop(colour=PieceColour.WHITE), "e4")
    new_board_1.place_piece(Bishop(colour=PieceColour.WHITE), "d4")

    # black pieces
    new_board_1.place_piece(King(colour=PieceColour.BLACK), "f8")

    new_board_2 = Board(new_game=False)

    # white pieces
    new_board_2.place_piece(Knight(colour=PieceColour.WHITE), "h4")
    new_board_2.place_piece(Knight(colour=PieceColour.WHITE), "g4")
    new_board_2.place_piece(King(colour=PieceColour.WHITE), "g1")
    new_board_2.place_piece(Bishop(colour=PieceColour.WHITE), "a5")
    new_board_2.place_piece(Bishop(colour=PieceColour.WHITE), "b5")

    # black pieces
    new_board_2.place_piece(King(colour=PieceColour.BLACK), "f8")

    strategy = OneStepAheadStrategy()
    board_1_score = strategy.board_score(new_board_1, colour)
    board_2_score = strategy.board_score(new_board_2, colour)
    print(board_1_score,board_2_score)

    expect = "Board 1"

    if board_1_score > board_2_score:
        return True, expect
    else:
        return False, expect

def board_score_test_2():
    new_board_1 = Board(new_game=False)

    # white pieces
    new_board_1.place_piece(Queen(colour=PieceColour.WHITE), "e5")
    new_board_1.place_piece(Pawn(colour=PieceColour.WHITE), "d5")
    new_board_1.place_piece(King(colour=PieceColour.WHITE), "g1")
    new_board_1.place_piece(Pawn(colour=PieceColour.WHITE), "e4")

    # black pieces
    new_board_1.place_piece(King(colour=PieceColour.BLACK), "f8")

    new_board_2 = Board(new_game=False)

    # white pieces
    new_board_2.place_piece(Rook(colour=PieceColour.WHITE), "e5")
    new_board_2.place_piece(Pawn(colour=PieceColour.WHITE), "d5")
    new_board_2.place_piece(King(colour=PieceColour.WHITE), "g1")
    new_board_2.place_piece(Pawn(colour=PieceColour.WHITE), "e4")

    # black pieces
    new_board_2.place_piece(King(colour=PieceColour.BLACK), "f8")

    strategy = OneStepAheadStrategy()
    board_1_score = strategy.board_score(new_board_1, colour)
    board_2_score = strategy.board_score(new_board_2, colour)
    print(board_1_score,board_2_score)

    expect = "Board 1"

    if board_1_score > board_2_score:
        return True, expect
    else:
        return False, expect

def board_score_test_3():
    new_board_1 = Board(new_game=False)

    # white pieces
    new_board_1.place_piece(Queen(colour=PieceColour.WHITE), "e5")
    new_board_1.place_piece(Pawn(colour=PieceColour.WHITE), "d4")
    new_board_1.place_piece(King(colour=PieceColour.WHITE), "f1")

    # black pieces
    new_board_1.place_piece(King(colour=PieceColour.BLACK), "e8")

    new_board_2 = Board(new_game=False)

    # white pieces
    new_board_2.place_piece(Queen(colour=PieceColour.WHITE), "d5")
    new_board_2.place_piece(King(colour=PieceColour.WHITE), "h1")
    new_board_2.place_piece(Pawn(colour=PieceColour.WHITE), "d4")

    # black pieces
    new_board_2.place_piece(King(colour=PieceColour.BLACK), "e8")

    strategy = OneStepAheadStrategy()
    board_1_score = strategy.board_score(new_board_1, colour)
    board_2_score = strategy.board_score(new_board_2, colour)
    print(board_1_score,board_2_score)

    expect = "Board 1"

    if board_1_score > board_2_score:
        return True, expect
    else:
        return False, expect

def board_score_test_4():
    new_board_1 = Board(new_game=False)

    # white pieces
    new_board_1.place_piece(Queen(colour=PieceColour.WHITE), "g8")
    new_board_1.place_piece(King(colour=PieceColour.WHITE), "f1")

    # black pieces
    new_board_1.place_piece(King(colour=PieceColour.BLACK), "b8")
    new_board_1.place_piece(Pawn(colour=PieceColour.BLACK), "c7")
    new_board_1.place_piece(Pawn(colour=PieceColour.BLACK), "b7")
    new_board_1.place_piece(Pawn(colour=PieceColour.BLACK), "a7")
    new_board_1.place_piece(Rook(colour=PieceColour.BLACK), "d6")

    new_board_2 = Board(new_game=False)

    # white pieces
    new_board_2.place_piece(Queen(colour=PieceColour.WHITE), "g5")
    new_board_2.place_piece(King(colour=PieceColour.WHITE), "g2")

    # black pieces
    new_board_1.place_piece(King(colour=PieceColour.BLACK), "b8")
    new_board_1.place_piece(Pawn(colour=PieceColour.BLACK), "c7")
    new_board_1.place_piece(Pawn(colour=PieceColour.BLACK), "b7")
    new_board_1.place_piece(Pawn(colour=PieceColour.BLACK), "a7")
    new_board_1.place_piece(Rook(colour=PieceColour.BLACK), "d6")

    strategy = OneStepAheadStrategy()
    board_1_score = strategy.board_score(new_board_1, colour)
    board_2_score = strategy.board_score(new_board_2, colour)
    print(board_1_score,board_2_score)

    expect = "Board 1"

    if board_1_score > board_2_score:
        return True, expect
    else:
        return False, expect

def board_score_test_5():
    new_board_1 = Board(new_game=False)

    # white pieces
    new_board_1.place_piece(Rook(colour=PieceColour.WHITE), "f1")
    new_board_1.place_piece(King(colour=PieceColour.WHITE), "g1")

    # black pieces
    new_board_1.place_piece(King(colour=PieceColour.BLACK), "b8")

    new_board_2 = Board(new_game=False)

    # white pieces
    new_board_2.place_piece(Rook(colour=PieceColour.WHITE), "h1")
    new_board_2.place_piece(King(colour=PieceColour.WHITE), "f1")

    # black pieces
    new_board_2.place_piece(King(colour=PieceColour.BLACK), "b8")

    strategy = OneStepAheadStrategy()
    board_1_score = strategy.board_score(new_board_1, colour)
    board_2_score = strategy.board_score(new_board_2, colour)
    print(board_1_score, board_2_score)

    expect = "Board 1"

    if board_1_score > board_2_score:
        return True, expect
    else:
        return False, expect

def board_score_test_6():
    new_board_1 = Board(new_game=False)

    # white pieces
    new_board_1.place_piece(Rook(colour=PieceColour.WHITE), "a7")
    new_board_1.place_piece(King(colour=PieceColour.WHITE), "e1")
    new_board_1.place_piece(Queen(colour=PieceColour.WHITE), "f7")

    # black pieces
    new_board_1.place_piece(King(colour=PieceColour.BLACK), "f8")

    new_board_2 = Board(new_game=False)

    # white pieces
    new_board_2.place_piece(Rook(colour=PieceColour.WHITE), "a7")
    new_board_2.place_piece(King(colour=PieceColour.WHITE), "e1")
    new_board_1.place_piece(Queen(colour=PieceColour.WHITE), "e6")

    # black pieces
    new_board_2.place_piece(King(colour=PieceColour.BLACK), "f8")

    strategy = OneStepAheadStrategy()
    board_1_score = strategy.board_score(new_board_1, colour)
    board_2_score = strategy.board_score(new_board_2, colour)
    print(board_1_score, board_2_score)

    expect = "Board 1"

    if board_1_score > board_2_score:
        return True, expect
    else:
        return False, expect

def board_score_test_7():
    new_board_1 = Board(new_game=False)

    # white pieces
    new_board_1.place_piece(Rook(colour=PieceColour.WHITE), "a7")
    new_board_1.place_piece(King(colour=PieceColour.WHITE), "e1")
    new_board_1.place_piece(Queen(colour=PieceColour.WHITE), "f7")

    # black pieces
    new_board_1.place_piece(King(colour=PieceColour.BLACK), "f8")

    new_board_2 = Board(new_game=False)

    # white pieces
    new_board_2.place_piece(Rook(colour=PieceColour.WHITE), "a7")
    new_board_2.place_piece(King(colour=PieceColour.WHITE), "f2")
    new_board_1.place_piece(Queen(colour=PieceColour.WHITE), "d5")

    # black pieces
    new_board_2.place_piece(King(colour=PieceColour.BLACK), "f8")

    strategy = OneStepAheadStrategy()
    board_1_score = strategy.board_score(new_board_1, colour)
    board_2_score = strategy.board_score(new_board_2, colour)
    print(board_1_score, board_2_score)

    expect = "Board 1"

    if board_1_score > board_2_score:
        return True, expect
    else:
        return False, expect

def board_score_test_8():
    new_board_1 = Board(new_game=False)

    # white pieces
    new_board_1.place_piece(Rook(colour=PieceColour.WHITE), "a7")
    new_board_1.place_piece(Rook(colour=PieceColour.WHITE), "h1")
    new_board_1.place_piece(King(colour=PieceColour.WHITE), "d3")
    new_board_1.place_piece(Queen(colour=PieceColour.WHITE), "c8")

    # black pieces
    new_board_1.place_piece(King(colour=PieceColour.BLACK), "f8")
    new_board_1.place_piece(Rook(colour=PieceColour.BLACK), "h6")

    new_board_2 = Board(new_game=False)

    # white pieces
    new_board_1.place_piece(Rook(colour=PieceColour.WHITE), "a7")
    new_board_1.place_piece(Rook(colour=PieceColour.WHITE), "h6")
    new_board_1.place_piece(King(colour=PieceColour.WHITE), "d3")
    new_board_1.place_piece(Queen(colour=PieceColour.WHITE), "g4")

    # black pieces
    new_board_1.place_piece(King(colour=PieceColour.BLACK), "f8")

    strategy = OneStepAheadStrategy()
    board_1_score = strategy.board_score(new_board_1, colour)
    board_2_score = strategy.board_score(new_board_2, colour)
    print(board_1_score, board_2_score)

    expect = "Board 1"

    if board_1_score > board_2_score:
        return True, expect
    else:
        return False, expect


if __name__ == '__main__':

    colour = PieceColour.WHITE

    board_score_tests = [
        # board_score_test_1(),
        # board_score_test_2(),
        # board_score_test_3(),
        # board_score_test_4(),
        # board_score_test_5(),
        # board_score_test_6(),
        # board_score_test_7(),
        board_score_test_8()
    ]

    for idx, (success, expected) in enumerate(board_score_tests):
        print(f"Running board score test {idx + 1}")
        print("Expect", expected, "to have a higher score")

        if success:
            print(f"Test {idx + 1} successful")
        else:
            print(f"Test {idx + 1} failed")
