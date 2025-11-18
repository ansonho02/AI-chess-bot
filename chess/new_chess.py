import pygame
from boards import Board
from models import PieceColour
from strategies import RandomStrategy, OneStepAheadStrategy, MinMaxStrategy, LLMMinMaxStrategy, LLMStrategy
from pygame import Surface


def draw_board(b: Board, s: Surface):
    for i in range(8):
        for j in range(8):
            piece = b.get_piece_by_position((i, j))
            if piece is not None:
                piece.draw(s)


def draw_legal_moves(b: Board, s: Surface, x: int, y: int):
    legal_moves = b.grid[x][y].legal_moves(b)
    for move in legal_moves:
        pygame.draw.circle(s, (80, 80, 80), (float(move[1] + 0.5) * 60, float(7 - move[0] + 0.5) * 60), 10)
    return legal_moves


def get_chess_position_to_board():
    x, y = pygame.mouse.get_pos()
    x, y = x // 60, y // 60
    return 7 - y, x


if __name__ == "__main__":
    pygame.init()

    # Screen parameters
    screen_width = 480
    screen_height = 480
    screen = pygame.display.set_mode((screen_width, screen_height))
    board_background = pygame.image.load("assets/chessboard.png")
    screen.blit(board_background, (0, 0))

    # Game parameters, player always moves first
    is_white_turn = True
    board = Board(new_game=True)
    running = True

    # Bot strategy
    strategy = LLMMinMaxStrategy()

    possible_moves = []
    piece_selected = None

    draw_board(board, screen)

    while running:
        total_bots_pieces = []
        best_move_pos = None
        best_piece_pos = None
        best_score = 0
        captured_piece = None

        colour_turn = PieceColour.WHITE if is_white_turn else PieceColour.BLACK
        pygame.display.update()

        if is_white_turn:
            for event in pygame.event.get():
                if event.type == pygame.MOUSEBUTTONUP:
                    i, j = get_chess_position_to_board()

                    selected_chess_piece = board.get_piece_by_position((i, j))
                    promotion = False

                    if possible_moves and (i, j) in possible_moves:
                        board.move_piece(piece_selected, (i, j))
                        screen.blit(board_background, (0, 0))
                        draw_board(board, screen)

                        possible_moves = []
                        piece_selected = None
                        is_white_turn = not is_white_turn

                    elif selected_chess_piece is not None and selected_chess_piece.colour == PieceColour.WHITE:
                        piece_selected = (i, j)
                        screen.blit(board_background, (0, 0))
                        draw_board(board, screen)
                        possible_moves = draw_legal_moves(board, screen, i, j)

        else:
            (initial_pos, moved_pos) = strategy.best_move(board, colour_turn)
            board.move_piece(initial_pos, moved_pos)

            screen.blit(board_background, (0, 0))
            draw_board(board, screen)

            is_white_turn = not is_white_turn

        # Check if opposition is checked
        opposition_colour = PieceColour.WHITE if colour_turn == PieceColour.BLACK else PieceColour.BLACK

        king_pos = board.get_king_pos(opposition_colour)
        king_is_in_check = board.check_if_king_is_in_check(opposition_colour, king_pos)
        if king_is_in_check:
            checkmate = board.is_checkmate(opposition_colour)
            if checkmate:
                print("Checkmate.")
                game_over = True
                running = False
            else:
                print(f"{opposition_colour} is in check.")

        pygame.display.update()
