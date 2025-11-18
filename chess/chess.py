import math
import random
import pygame


class Piece:
    def __init__(self, colour, name, image, piece_value, starting_position):
        self.name = name
        self.image = image
        self.colour = colour
        self.piece_value = piece_value
        self.starting_position = starting_position
        self.current_position = starting_position

    def __str__(self):
        return self.colour + " " + self.name

    def move(self, legal_moves, board):
        pass

    def raw_moves(self, current_position, board):
        pass

    def legal_moves(self, current_position, board):
        pass

    def draw(self, screen):
        pass

    def scale(self):
        """Converts current position into pygame co-ordinate system"""
        y, x = self.current_position
        return 0.5 + 60 * x, 0.5 + 60 * (7 - y)


class Board:
    def __init__(self, new_game=True):
        self.grid = [[None for i in range(8)] for j in range(8)]
        if new_game:
            for i in range(8):
                for j in range(8):
                    if i == 1 or i == 0:
                        colour = "white"
                    if i == 6 or i == 7:
                        colour = "black"

                    if i == 1 or i == 6:
                        self.grid[i][j] = Pawn(name="Pawn", image=None, colour=colour, piece_value=10,
                                               starting_position=(i, j))
                    if i == 0 and j == 0 or i == 0 and j == 7 or i == 7 and j == 0 or i == 7 and j == 7:
                        self.grid[i][j] = Rook(name="Rook", image=None, colour=colour, piece_value=50,
                                               starting_position=(i, j))
                    if i == 0 and j == 1 or i == 0 and j == 6 or i == 7 and j == 1 or i == 7 and j == 6:
                        self.grid[i][j] = Knight(name="Knight", image=None, colour=colour, piece_value=30,
                                                 starting_position=(i, j))
                    if i == 0 and j == 2 or i == 0 and j == 5 or i == 7 and j == 2 or i == 7 and j == 5:
                        self.grid[i][j] = Bishop(name="Bishop", image=None, colour=colour, piece_value=30,
                                                 starting_position=(i, j))
                    if i == 0 and j == 3 or i == 7 and j == 3:
                        self.grid[i][j] = Queen(name="Queen", image=None, colour=colour, piece_value=90,
                                                starting_position=(i, j))
                    if i == 0 and j == 4 or i == 7 and j == 4:
                        self.grid[i][j] = King(name="King", image=None, colour=colour, piece_value=900,
                                               starting_position=(i, j))

    def score(self, turn):
        black_score = 0
        white_score = 0

        pawnScore = [
            [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0],
            [0.5, 1.0, 1.0, -2.0, -2.0, 1.0, 1.0, 0.5],
            [0.5, -0.5, -1.0, 0.0, 0.0, -1.0, -0.5, 0.5],
            [0.0, 0.0, 0.0, 2.0, 2.0, 0.0, 0.0, 0.0],
            [0.5, 0.5, 1.0, 2.5, 2.5, 1.0, 0.5, 0.5],
            [1.0, 1.0, 2.0, 3.0, 3.0, 2.0, 1.0, 1.0],
            [5.0, 5.0, 5.0, 5.0, 5.0, 5.0, 5.0, 5.0],
            [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0],
        ]

        knightScore = [
            [-5.0, -4.0, -3.0, -3.0, -3.0, -3.0, -4.0, -5.0],
            [-4.0, -2.0, 0.0, 0.5, 0.5, 0.0, -2.0, -4.0],
            [-3.0, 0.5, 1.0, 1.5, 1.5, 1.0, 0.5, -3.0],
            [-3.0, 0.0, 1.5, 2.0, 2.0, 1.5, 0.0, -3.0],
            [-3.0, 0.5, 1.5, 2.0, 2.0, 1.5, 0.5, -3.0],
            [-3.0, 0.0, 1.0, 1.5, 1.5, 1.0, 0.0, -3.0],
            [-4.0, -2.0, 0.0, 0.0, 0.0, 0.0, -2.0, -4.0],
            [-5.0, -4.0, -3.0, -3.0, -3.0, -3.0, -4.0, -5.0],
        ]

        bishopScore = [
            [-2.0, -1.0, -1.0, -1.0, -1.0, -1.0, -1.0, -2.0],
            [-1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, -1.0],
            [-1.0, 0.0, 0.5, 1.0, 1.0, 0.5, 0.0, -1.0],
            [-1.0, 0.5, 0.5, 1.0, 1.0, 0.5, 0.5, -1.0],
            [-1.0, 0.0, 1.0, 1.0, 1.0, 1.0, 0.0, -1.0],
            [-1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, -1.0],
            [-1.0, 0.5, 0.0, 0.0, 0.0, 0.0, 0.5, -1.0],
            [-2.0, -1.0, -1.0, -1.0, -1.0, -1.0, -1.0, -2.0]
        ]

        rookScore = [
            [0.0, 0.0, 0.0, 0.5, 0.5, 0.0, 0.0, 0.0],
            [-0.5, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, -0.5],
            [-0.5, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, -0.5],
            [-0.5, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, -0.5],
            [-0.5, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, -0.5],
            [-0.5, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, -0.5],
            [0.5, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 0.5],
            [0.0, 0.0, 0.0, 0.5, 0.5, 0.0, 0.0, 0.0],
        ]

        queenScore = [
            [-2.0, -1.0, -1.0, -0.5, -0.5, -1.0, -1.0, -2.0],
            [-1, 0.0, 0.5, 0.0, 0.0, 0.0, 0.0, -1.0],
            [-1.0, 0.5, 0.5, 0.5, 0.5, 0.5, 0.0, -1.0],
            [0.0, 0.0, 0.5, 0.5, 0.5, 0.5, 0.0, -0.5],
            [-0.5, 0.0, 0.5, 0.5, 0.5, 0.5, 0.0, -0.5],
            [-1.0, 0.0, 0.5, 0.5, 0.5, 0.5, 0.0, -1.0],
            [-1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, -1.0],
            [-2.0, -1.0, -1.0, -0.5, -0.5, -1.0, -1.0, -2.0],
        ]

        kingScore = [
            [2.0, 3.0, 1.0, 0.0, 0.0, 1.0, 3.0, 2.0],
            [2.0, 2.0, 0.0, 0.0, 0.0, 0.0, 2.0, 2.0],
            [-1.0, -2.0, -2.0, -2.0, -2.0, -2.0, -2.0, -1.0],
            [-2.0, -3.0, -3.0, -4.0, -4.0, -3.0, -3.0, -2.0],
            [-3.0, -4.0, -4.0, -5.0, -5.0, -4.0, -4.0, -3.0],
            [-3.0, -4.0, -4.0, -5.0, -5.0, -4.0, -4.0, -3.0],
            [-3.0, -4.0, -4.0, -5.0, -5.0, -4.0, -4.0, -3.0],
            [-3.0, -4.0, -4.0, -5.0, -5.0, -4.0, -4.0, -3.0],
        ]

        score_map = {"Pawn": pawnScore, "Knight": knightScore, "Bishop": bishopScore, "Rook": rookScore,
                     "Queen": queenScore, "King": kingScore}

        for i in range(8):
            for j in range(8):
                if self.grid[i][j] is not None and self.grid[i][j].name in score_map:
                    if self.grid[i][j].colour == "black":
                        black_score += self.grid[i][j].piece_value * score_map[self.grid[i][j].name][7 - i][j]
                    elif self.grid[i][j].colour == "white":
                        white_score += self.grid[i][j].piece_value * score_map[self.grid[i][j].name][i][j]

        if turn == "black":
            return black_score - white_score
        else:
            return white_score - black_score

    def move_piece(self, current_position, new_position):
        # update the pieces from current to new position in grid
        (x1, y1) = current_position
        x2, y2 = new_position
        piece = self.grid[x1][y1]
        piece.current_position = new_position
        self.grid[x2][y2] = self.grid[x1][y1]
        self.grid[x1][y1] = None

    def convert_position_to_coordinate(self, position):
        # convert to coordinate (e.g. e5 --> (4,4), d5 --> (4,3), c7 --> (6,2)
        columns = {"a": 0, "b": 1, "c": 2, "d": 3, "e": 4, "f": 5, "g": 6, "h": 7}

        y = columns[position[0]]
        x = int(position[1]) - 1

        return x, y

    def place_piece(self, piece, position):
        x, y = self.convert_position_to_coordinate(position)
        self.grid[x][y] = piece

    def get_piece_by_position(self, position):
        x, y = self.convert_position_to_coordinate(position)

        return self.grid[x][y]

    def get_king_pos(self, colour):
        king_pos = ()
        for i in range(8):
            for j in range(8):
                if self.grid[i][j] is not None:
                    if self.grid[i][j].colour == colour and self.grid[i][j].name == "King":
                        king_pos = (i, j)
        return king_pos

    def check_if_move_is_legal(self, possible_moves, input_position):
        for i in possible_moves:
            if i == input_position:
                return True
        return False

    def check_if_king_is_in_check(self, colour, king_pos):

        for i in range(8):
            for j in range(8):
                if self.grid[i][j] is not None:
                    if self.grid[i][j].colour != colour:
                        possible_moves_for_piece = self.grid[i][j].raw_moves((i, j), self)
                        for move in possible_moves_for_piece:
                            if move == king_pos:
                                return True
        return False

    def is_checkmate(self, colour):
        king_pos = self.get_king_pos(colour)
        king = self.grid[king_pos[0]][king_pos[1]]
        possible_moves_for_king = self.grid[king_pos[0]][king_pos[1]].legal_moves(king_pos, self)

        for king_move in possible_moves_for_king:
            temp = self.grid[king_move[0]][king_move[1]]
            original_position = king_pos
            self.grid[king_move[0]][king_move[1]] = king
            self.grid[king_pos[0]][king_pos[1]] = None

            if not self.check_if_king_is_in_check(colour, king_move):
                self.grid[original_position[0]][original_position[1]] = king
                self.grid[king_move[0]][king_move[1]] = temp
                return False

            self.grid[original_position[0]][original_position[1]] = king
            self.grid[king_move[0]][king_move[1]] = temp

        # A pieces can block the check

        for i in range(8):
            for j in range(8):
                possible_moves_for_block_piece = []
                if self.grid[i][j] is not None and self.grid[i][j].colour == colour and self.grid[i][j].name != "King":
                    possible_moves_for_block_piece = self.grid[i][j].legal_moves((i, j), self)

                for block_move in possible_moves_for_block_piece:
                    temp = self.grid[block_move[0]][block_move[1]]
                    self.grid[block_move[0]][block_move[1]] = self.grid[i][j]
                    self.grid[i][j] = None

                    if not self.check_if_king_is_in_check(colour, king_pos):
                        self.grid[i][j] = self.grid[block_move[0]][block_move[1]]
                        self.grid[block_move[0]][block_move[1]] = temp
                        return False

                    self.grid[i][j] = self.grid[block_move[0]][block_move[1]]
                    self.grid[block_move[0]][block_move[1]] = temp

        return True


class Pawn(Piece):
    def __init__(self, name, image, colour, piece_value, starting_position=None):
        super().__init__(colour, name, image, piece_value, starting_position)

    def raw_moves(self, current_position, board):
        (i, j) = current_position
        possible_moves = []

        if self.colour == "black":
            if self.starting_position == current_position:
                possible_moves.append((i - 1, j))
                if board.grid[i-1][j] is None:
                    possible_moves.append((i - 2, j))

            if (0 <= i - 1 < 8 and 0 <= j < 8) and board.grid[i - 1][j] is None:
                possible_moves.append((i - 1, j))
            if 0 <= i - 1 < 8 and 0 <= j - 1 < 8:
                possible_moves.append((i - 1, j - 1))
            if 0 <= i - 1 < 8 and 0 <= j + 1 < 8:
                possible_moves.append((i - 1, j + 1))

        if self.colour == "white":
            if self.starting_position == current_position:
                possible_moves.append((i + 1, j))
                if board.grid[i+1][j] is None:
                    possible_moves.append((i + 2, j))

            if (0 <= i + 1 < 8 and 0 <= j < 8) and board.grid[i + 1][j] is None:
                possible_moves.append((i + 1, j))
            if 0 <= i + 1 < 8 and 0 <= j + 1 < 8:
                possible_moves.append((i + 1, j + 1))
            if 0 <= i + 1 < 8 and 0 <= j - 1 < 8:
                possible_moves.append((i + 1, j - 1))

        return possible_moves

    def legal_moves(self, current_position, board):

        (i, j) = current_position
        legal_moves = []
        possible_moves = self.raw_moves(current_position, board)

        king_pos = board.get_king_pos(self.colour)
        piece = board.grid[i][j]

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
                        if move[1] == j:
                            legal_moves.append(move)
                    else:
                        opposition_colour = board.grid[move[0]][move[1]].colour
                        if opposition_colour != self.colour and move[1] != j:
                            legal_moves.append(move)

        return legal_moves

    def draw(self, screen):
        if self.colour == "white":
            pawn_image = pygame.image.load("assets/wpawn.png")
        else:
            pawn_image = pygame.image.load("assets/bpawn.png")

        screen.blit(pawn_image, self.scale())


class Knight(Piece):
    def __init__(self, name, image, colour, piece_value, starting_position=None):
        super().__init__(colour, name, image, piece_value, starting_position)

    def raw_moves(self, current_position, board):
        (i, j) = current_position
        possible_moves = [(i + 2, j + 1), (i + 2, j - 1), (i - 2, j + 1), (i - 2, j - 1), (i + 1, j + 2),
                          (i + 1, j - 2), (i - 1, j + 2), (i - 1, j - 2)]

        return possible_moves

    def legal_moves(self, current_position, board):
        (i, j) = current_position
        legal_moves = []
        possible_moves = self.raw_moves(current_position, board)

        king_pos = board.get_king_pos(self.colour)
        piece = board.grid[i][j]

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

        return legal_moves

    def draw(self, screen):
        if self.colour == "white":
            knight_image = pygame.image.load("assets/wknight.png")
        else:
            knight_image = pygame.image.load("assets/bknight.png")

        screen.blit(knight_image, self.scale())


class Bishop(Piece):
    def __init__(self, name, image, colour, piece_value, starting_position=None):
        super().__init__(colour, name, image, piece_value, starting_position)

    def raw_moves(self, current_position, board):
        (i, j) = current_position
        possible_moves = {}
        directions = {(1, 1): False, (1, -1): False, (-1, -1): False, (-1, 1): False}

        for direction in directions:
            blocked = False
            step = 1
            while step <= 7 and not blocked:
                new_i = i + direction[0] * step
                new_j = j + direction[1] * step
                if 0 <= new_i < 8 and 0 <= new_j < 8:
                    possible_moves[(new_i, new_j)] = direction
                    if board.grid[new_i][new_j] is not None:
                        blocked = True
                else:
                    blocked = True

                step += 1

        return possible_moves

    def legal_moves(self, current_position, board):
        (i, j) = current_position
        possible_moves = self.raw_moves(current_position, board)
        # possible_moves = {}
        legal_moves = []
        # directions = {(1,1):False,(1,-1):False,(-1,-1):False,(-1,1):False}

        king_pos = board.get_king_pos(self.colour)
        piece = board.grid[i][j]

        # for direction in directions:
        #     for step in range(1,8):
        #         new_i = i + direction[0] * step
        #         new_j = j + direction[1] * step
        #         if 0 <= new_i < 8 and 0 <= new_j < 8:
        #             possible_moves[(new_i,new_j)] = direction

        for move in possible_moves:
            # direction = possible_moves[move]
            # if directions[direction]:
            #     continue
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
                        # directions[direction] = True
                        opposition_colour = board.grid[move[0]][move[1]].colour
                        if opposition_colour != self.colour:
                            legal_moves.append(move)

        return legal_moves

    def draw(self, screen):
        if self.colour == "white":
            bishop_image = pygame.image.load("assets/wbishop.png")
        else:
            bishop_image = pygame.image.load("assets/bbishop.png")

        screen.blit(bishop_image, self.scale())


class Rook(Piece):
    def __init__(self, name, image, colour, piece_value, starting_position=None):
        super().__init__(colour, name, image, piece_value, starting_position)

    def raw_moves(self, current_position, board):
        (i, j) = current_position
        possible_moves = {}
        directions = {(1, 0): False, (0, 1): False, (0, -1): False, (-1, 0): False}

        for direction in directions:
            blocked = False
            step = 1
            while step <= 7 and not blocked:
                new_i = i + direction[0] * step
                new_j = j + direction[1] * step
                if 0 <= new_i < 8 and 0 <= new_j < 8:
                    possible_moves[(new_i, new_j)] = direction
                    if board.grid[new_i][new_j] is not None:
                        blocked = True
                else:
                    blocked = True

                step += 1

        return possible_moves

    def legal_moves(self, current_position, board):
        (i, j) = current_position
        possible_moves = self.raw_moves(current_position, board)
        legal_moves = []
        # directions = {(1,0):False,(0,1):False,(0,-1):False,(-1,0):False}

        king_pos = board.get_king_pos(self.colour)
        piece = board.grid[i][j]

        # for direction in directions:
        #     for step in range(1,8):
        #         new_i = i + direction[0] * step
        #         new_j = j + direction[1] * step
        #         if 0 <= new_i < 8 and 0 <= new_j < 8:
        #             possible_moves[(new_i,new_j)] = direction

        for move in possible_moves:
            # direction = possible_moves[move]
            # if directions[direction]:
            #     continue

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
                        # directions[direction] = True
                        opposition_colour = board.grid[move[0]][move[1]].colour
                        if opposition_colour != self.colour:
                            legal_moves.append(move)

        return legal_moves

    def draw(self, screen):
        if self.colour == "white":
            rook_image = pygame.image.load("assets/wrook.png")
        else:
            rook_image = pygame.image.load("assets/brook.png")

        screen.blit(rook_image, self.scale())


class Queen(Piece):
    def __init__(self, name, image, colour, piece_value, starting_position=None):
        super().__init__(colour, name, image, piece_value, starting_position)

    def raw_moves(self, current_position, board):
        (i, j) = current_position
        possible_moves = {}
        directions = {(0, 1): False, (0, -1): False, (1, 0): False, (-1, 0): False, (1, 1): False, (-1, 1): False,
                      (1, -1): False, (-1, -1): False}

        for direction in directions:
            blocked = False
            step = 1
            while step <= 7 and not blocked:
                new_i = i + direction[0] * step
                new_j = j + direction[1] * step
                if 0 <= new_i < 8 and 0 <= new_j < 8:
                    possible_moves[(new_i, new_j)] = direction
                    if board.grid[new_i][new_j] is not None:
                        blocked = True
                else:
                    blocked = True

                step += 1

        return possible_moves

    def legal_moves(self, current_position, board):

        (i, j) = current_position
        possible_moves = self.raw_moves(current_position, board)
        legal_moves = []
        # directions = {(0,1):False,(0,-1):False,(1,0):False,(-1,0):False,(1,1):False,(-1,1):False,(1,-1):False,(-1,-1):False}

        king_pos = board.get_king_pos(self.colour)
        piece = board.grid[i][j]

        # for direction in directions:
        #     for step in range(1,8):
        #         new_i = i + direction[0] * step
        #         new_j = j + direction[1] * step
        #         if 0 <= new_i < 8 and 0 <= new_j < 8:
        #             possible_moves[(new_i, new_j)] = direction

        for move in possible_moves:
            # direction = possible_moves[move]
            # if directions[direction]:
            #     continue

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
                        # directions[direction] = True
                        opposition_colour = board.grid[move[0]][move[1]].colour
                        if opposition_colour != self.colour:
                            legal_moves.append(move)

        return legal_moves

    def draw(self, screen):
        if self.colour == "white":
            queen_image = pygame.image.load("assets/wqueen.png")
        else:
            queen_image = pygame.image.load("assets/bqueen.png")

        screen.blit(queen_image, self.scale())


class King(Piece):
    def __init__(self, name, image, colour, piece_value, starting_position=None):
        super().__init__(colour, name, image, piece_value, starting_position)

    def raw_moves(self, current_position, board):
        (i, j) = current_position
        possible_moves = [(i, j + 1), (i, j - 1), (i + 1, j), (i - 1, j), (i + 1, j + 1), (i + 1, j - 1),
                          (i - 1, j + 1), (i - 1, j - 1)]

        return possible_moves

    def legal_moves(self, current_position, board):

        (i, j) = current_position
        king_pos = board.get_king_pos(self.colour)
        legal_moves = []
        king = board.grid[king_pos[0]][king_pos[1]]
        possible_moves = self.raw_moves(current_position, board)
        castling_white = True
        castling_black = True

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

        #castling
            if board.grid[0][4] is None:
                castling_white = False
            if board.grid[7][4] is None:
                castling_black = False

            if self.colour == "white":
                if castling_white:
                    if board.grid[0][5] is None and board.grid[0][6] is None:
                        legal_moves.append((i,j+2))
                    elif board.grid[0][1] is None and board.grid[0][2] is None and board.grid[0][3] is None:
                        legal_moves.append((i,j-2))

            else:
                if castling_black:
                    if board.grid[7][5] is None and board.grid[7][6] is None:
                        legal_moves.append((i,j+2))
                    elif board.grid[7][1] is None and board.grid[7][2] is None and board.grid[7][3] is None:
                        legal_moves.append((i,j-2))



            # else:


        return legal_moves

    def draw(self, screen):
        if self.colour == "white":
            king_image = pygame.image.load("assets/wking.png")
        else:
            king_image = pygame.image.load("assets/bking.png")

        screen.blit(king_image, self.scale())


def Use_random(board, total_bots_pieces):
    random_number_1 = random.randint(0, len(total_bots_pieces) - 1)
    bots_chosen_piece = total_bots_pieces[random_number_1][0]
    position_of_bots_chosen_piece = total_bots_pieces[random_number_1][1]
    possible_moves_for_bots_chosen_piece = bots_chosen_piece.legal_moves(position_of_bots_chosen_piece, board)

    while not possible_moves_for_bots_chosen_piece:
        random_number_1 = random.randint(0, len(total_bots_pieces) - 1)
        bots_chosen_piece = total_bots_pieces[random_number_1][0]
        position_of_bots_chosen_piece = total_bots_pieces[random_number_1][1]
    print(f"The bot has chosen a {bots_chosen_piece}")

    random_number_2 = random.randint(0, len(possible_moves_for_bots_chosen_piece) - 1)

    board.move_piece(position_of_bots_chosen_piece, possible_moves_for_bots_chosen_piece[random_number_2])


def Bots_AI(board, total_bots_pieces):
    colour_turn = "black"
    captured_piece = None
    best_move_pos = None
    best_piece_pos = None
    best_score = -math.inf  # changed

    for i in range(len(total_bots_pieces)):

        possible_moves_for_bots_pieces = total_bots_pieces[i][0].legal_moves(total_bots_pieces[i][1], board)
        for move in possible_moves_for_bots_pieces:

            if board.grid[move[0]][move[1]] is not None:
                if board.grid[move[0]][move[1]].colour != "black":
                    captured_piece = board.grid[move[0]][move[1]]

            board.move_piece(total_bots_pieces[i][1], move)

            current_score = board.score(colour_turn)
            if current_score > best_score:
                best_score = current_score
                best_piece_pos = total_bots_pieces[i][1]
                best_move_pos = move

            board.move_piece(move, total_bots_pieces[i][1])

            if captured_piece:
                board.grid[move[0]][move[1]] = captured_piece

            captured_piece = None

    board.move_piece(best_piece_pos, best_move_pos)



def print_board(board):
    for i in range(7, -1, -1):
        row = []
        for j in range(8):
            row.append(str(board.grid[i][j]))
        print(row)


def game():
    game_over = False
    board = Board(new_game=True)
    is_white_turn = True
    total_bots_pieces = []

    while not game_over:
        print_board(board)
        print("---------")

        # White or black's turn
        colour_turn = "white"
        if not is_white_turn:
            colour_turn = "black"
        print(f"Its {colour_turn}'s turn.")

        use_random = False

        overall_score = board.score(colour_turn)
        if overall_score > 0:
            print(overall_score, ", Black's winning.")
        elif overall_score < 0:
            print(overall_score, ", White's winning")
        else:
            print(overall_score)

        if colour_turn == "black":
            for i in range(8):
                for j in range(8):
                    if board.grid[i][j] is not None:
                        if board.grid[i][j].colour == "black" and board.grid[i][j].legal_moves((i, j), board):
                            total_bots_pieces.append((board.grid[i][j], (i, j)))

            if use_random:
                Use_random(board, total_bots_pieces)

            else:
                Bots_AI(board, total_bots_pieces)

        else:
            piece_selected = []
            valid_move = False
            current_position_of_piece = []

            while not valid_move:
                current_position_of_piece = board.convert_position_to_coordinate(input("Move from: "))
                piece_selected = board.grid[current_position_of_piece[0]][current_position_of_piece[1]]

                if piece_selected is None:
                    print("Empty square. Try again.")
                else:
                    colour_of_piece_selected = str(piece_selected)[0:5]
                    if colour_of_piece_selected != colour_turn:
                        print("You are trying to move a pieces in the wrong colour. Try again.")
                    else:
                        possible_moves_for_piece = piece_selected.legal_moves(current_position_of_piece, board)
                        if not possible_moves_for_piece:
                            print("This pieces has no legal moves.")
                        else:
                            valid_move = True

            print("You are moving: ", str(piece_selected))

            # If yes, ask for where they want to move it to
            position_to_move = board.convert_position_to_coordinate(input("Where would you want to move it to? "))

            # check if that position is legal
            possible_moves_for_piece = piece_selected.legal_moves(current_position_of_piece, board)
            position_legal = board.check_if_move_is_legal(possible_moves_for_piece, position_to_move)

            while not position_legal:
                print("Move is not legal.")
                position_to_move = board.convert_position_to_coordinate(
                    input("Where would you want to move it to? (e.g. e4) \n"))
                possible_moves_for_piece = piece_selected.legal_moves(current_position_of_piece, board)
                position_legal = board.check_if_move_is_legal(possible_moves_for_piece, position_to_move)

            board.move_piece(current_position_of_piece, position_to_move)

            # if piece_selected.name == "Pawn":
            #     if position_to_move[1] == 7:
            #         piece_change = input("Which pieces do you want to change it to: ")
            #         board.grid[position_to_move[0]][position_to_move[1]] = piece_change

        king_pos = board.get_king_pos(colour_turn)
        king_is_in_check = board.check_if_king_is_in_check(colour_turn, king_pos)
        if king_is_in_check:
            checkmate = board.is_checkmate(colour_turn)
            if checkmate:
                print("Checkmate.")
                game_over = True
            else:
                print(f"{colour_turn} is in check.")

        is_white_turn = not is_white_turn


if __name__ == "__main__":
    game()

# HW:
# Understand if its the bots move √
# If yes, select a RANDOM MOVABLE pieces (go through all pieces and check if movable, select one at random) √
# For that pieces, print out what that pieces is and print out a RANDOM move it can do √
# Actually do the move and print it out √

# Extension:
# create a scoring function to the board (come up with a few), enum √
# 1. assign a value to every pieces and sum them up √
# 2. only take into account of the position (e.g. at the centre = higher score than at the edge) √
# 3. combine both (multiply them 1 and 2) √
# Do some research of scoring functions of the board (values to assign to a pieces and test it) √

# for all possible moves, make the best move according to the scoring function √

# Have not done:
# Castling
# Stalemate
