import pygame
from chess import Board, Bots_AI, Use_random, Queen


def draw_board(board, screen):
    for i in range(8):
        for j in range(8):
            if board.grid[i][j] is not None:
                board.grid[i][j].draw(screen)

def draw_legal_moves(board, screen, i, j):
    legal_moves = board.grid[i][j].legal_moves((i, j), board)
    for move in legal_moves:
        pygame.draw.circle(screen, (80,80,80), (float(move[1]+0.5)*60,float(7-move[0]+0.5)*60), 10)
    return legal_moves

def get_chess_position_to_board():
    x, y = pygame.mouse.get_pos()
    x, y = x // 60, y // 60
    return 7 - y, x


if __name__ == "__main__":
    pygame.init()
    is_white_turn = True

    screen_width = 480
    screen_height = 480
    screen = pygame.display.set_mode((screen_width, screen_height))
    board_background = pygame.image.load("assets/chessboard.png")

    use_random = False

    board = Board(new_game=True)
    screen.blit(board_background, (0, 0))

    possible_moves = []

    running = True
    piece_selected = None

    while running:
        total_bots_pieces = []
        best_move_pos = None
        best_piece_pos = None
        best_score = 0
        captured_piece = None

        promotion = False
        castling_white = True
        castling_black = True

        colour_turn = "white"
        if not is_white_turn:
            colour_turn = "black"
        draw_board(board, screen)
        pygame.display.update()

        if is_white_turn:
            for event in pygame.event.get():
                if event.type == pygame.MOUSEBUTTONUP:
                    i, j = get_chess_position_to_board()
                    promotion = False

                    if possible_moves and (i,j) in possible_moves:


                        #Pawn promotion
                        if board.grid[piece_selected[0]][piece_selected[1]] is not None:
                            if board.grid[piece_selected[0]][piece_selected[1]].name == "Pawn":
                                if i == 7 in (i,j):
                                    print("reached")
                                    promotion = True

                        #Castling
                            if board.grid[0][4] is None:
                                castling_white = False

                            if castling_white:
                                if board.grid[piece_selected[0]][piece_selected[1]].name == "King":
                                    if (board.grid[0][7].name == "Rook" and board.grid[0][7].colour == "white") and (i,j) == (0,6):
                                        board.move_piece((0,7),(0,5))

                                    elif (board.grid[0][0].name == "Rook" and board.grid[0][0].colour == "white") and (i,j) == (0,2):
                                        board.move_piece((0, 0), (0, 3))

                            board.move_piece(piece_selected, (i, j))

                        if promotion and board.grid[i][j] is not None:
                            board.grid[i][j] =  Queen(name="Queen", image=None, colour="white", piece_value=90,
                                                starting_position=None)

                        screen.blit(board_background, (0, 0))
                        draw_board(board, screen)


                        possible_moves = []
                        piece_selected = None
                        is_white_turn = not is_white_turn


                    elif board.grid[i][j] is not None and board.grid[i][j].colour != "black":
                        piece_selected = (i,j)
                        screen.blit(board_background, (0, 0))
                        draw_board(board, screen)
                        possible_moves = draw_legal_moves(board, screen, i, j)

        else:
            for i in range(8):
                for j in range(8):
                    if board.grid[i][j] is not None:
                        if board.grid[i][j].colour == "black" and board.grid[i][j].legal_moves((i,j), board):
                            total_bots_pieces.append((board.grid[i][j],(i,j)))

            if use_random:
                Use_random(board, total_bots_pieces)
            else:
                Bots_AI(board, total_bots_pieces)

            if board.grid[7][4] is None:
                castling_black = False

            if castling_black:

                    if (board.grid[7][7].name == "Rook" and board.grid[7][7].colour == "black") and board.grid[7][6].name == "King":
                        board.move_piece((7, 7), (7, 5))

                    elif (board.grid[7][0].name == "Rook" and board.grid[7][0].colour == "black") and board.grid[7][2].name == "King":
                        board.move_piece((7, 0), (7, 3))


            screen.blit(board_background, (0, 0))
            draw_board(board, screen)

            is_white_turn = not is_white_turn

        if colour_turn == "white":
            colour_turn = "black"
        else:
            colour_turn = "white"

        king_pos = board.get_king_pos(colour_turn)
        king_is_in_check = board.check_if_king_is_in_check(colour_turn, king_pos)
        if king_is_in_check:
            print("check")
            checkmate = board.is_checkmate(colour_turn)
            if checkmate:
                print("Checkmate.")
                game_over = True
            else:
                print(f"{colour_turn} is in check.")

        pygame.display.update()


# Initial visuals
# initialise the chess board   done
# place the pieces on the correct squares on the grid   done

# Game interactions
# Click on each pieces -> shows the possible legal moves (dot on the squares)  done
# Click on legal move square -> makes the move   done
# Include white/black turns  done
# Checkmate -> pops up a rectangle saying who won

# Issues
# AI does not care if its in check
# Need to add user check too
# AI moves into check willingly