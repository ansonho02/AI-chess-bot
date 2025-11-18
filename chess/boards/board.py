from typing import List, Optional, Tuple, Set

from models import PieceColour, PieceName
from pieces import Piece, Pawn, Bishop, King, Knight, Rook, Queen

class Board:
    def __init__(self, new_game=True):
        self.grid: List[List[Optional[Piece]]] = [[None for _ in range(8)] for _ in range(8)]
        if new_game:
            for i in range(8):
                for j in range(8):
                    colour = PieceColour.WHITE
                    if i == 6 or i == 7:
                        colour = PieceColour.BLACK

                    if i == 1 or i == 6:
                        self.grid[i][j] = Pawn(colour=colour, starting_position=(i, j))

                    if i == 0 and j == 0 or i == 0 and j == 7 or i == 7 and j == 0 or i == 7 and j == 7:
                        self.grid[i][j] = Rook(colour=colour, starting_position=(i, j))

                    if i == 0 and j == 1 or i == 0 and j == 6 or i == 7 and j == 1 or i == 7 and j == 6:
                        self.grid[i][j] = Knight(colour=colour, starting_position=(i, j))

                    if i == 0 and j == 2 or i == 0 and j == 5 or i == 7 and j == 2 or i == 7 and j == 5:
                        self.grid[i][j] = Bishop(colour=colour, starting_position=(i, j))

                    if i == 0 and j == 3 or i == 7 and j == 3:
                        self.grid[i][j] = Queen(colour=colour, starting_position=(i, j))

                    if i == 0 and j == 4 or i == 7 and j == 4:
                        self.grid[i][j] = King(colour=colour, starting_position=(i, j))


    def get_all_pieces_by_colour(self, colour: PieceColour) -> List[Piece]:
        pieces = []
        for i in range(8):
            for j in range(8):
                piece = self.grid[i][j]
                if piece is not None and piece.colour == colour:
                    pieces.append(piece)
        return pieces

    @staticmethod
    def check_castle_condition(piece1, piece2):
        return piece2 is not None and piece2.colour == piece1.colour and (
                isinstance(piece2, Rook) and isinstance(piece1, King) or
                isinstance(piece2, King) and isinstance(piece1, Rook)) and \
            not piece2.moved and not piece1.moved


    def move_piece(self, current_position: Tuple[int, int], new_position: Tuple[int, int]):
        (x1, y1) = current_position
        (x2, y2) = new_position

        # error cuz of uncastling where the king and rook are in different positions

        piece = self.grid[x1][y1]
        piece2 = self.grid[x2][y2]
        self.grid[x1][y1] = None
        self.grid[x2][y2] = None
        castle = False
        moved_position = new_position

        # castling
        if self.check_castle_condition(piece, piece2):
            # king is making the move
            if y1 == 4:
                if y2 == 0:
                    y1 = 3
                    y2 = 2
                else:
                    # y2 == 7:
                    y1 = 5
                    y2 = 6
            # rook is making the move onto king
            elif y2 == 4:
                if y1 == 0:
                    y1 = 2
                    y2 = 3
                else:
                    # y1 == 7:
                    y1 = 6
                    y2 = 5

            moved_position = (x2, y2)
            piece2.current_position = (x1, y1)
            self.grid[x1][y1] = piece2
            piece2.moved = True
            castle = True

        # pawn upgrade
        if isinstance(piece, Pawn):
            if piece.colour == PieceColour.WHITE and x2 == 7 or piece.colour == PieceColour.BLACK and x2 == 0:
                piece_upgrade = PieceName.QUEEN.value
                if piece_upgrade == PieceName.QUEEN.value:
                    piece = Queen(piece.colour, (x2,y2))
                if piece_upgrade == PieceName.KNIGHT.value:
                    piece = Knight(piece.colour, (x2,y2))
                if piece_upgrade == PieceName.BISHOP.value:
                    piece = Bishop(piece.colour, (x2,y2))
                if piece_upgrade == PieceName.ROOK.value:
                    piece = Rook(piece.colour, (x2,y2))

        piece.current_position = moved_position
        self.grid[x2][y2] = piece
        piece.moved = True

        if castle:
            return (current_position, moved_position), (new_position, (x1, y1))
        else:
            return (current_position, moved_position), None

    @staticmethod
    def convert_position_to_coordinate(position):
        # convert to coordinate (e.g. e5 --> (4,4), d5 --> (4,3), c7 --> (6,2)
        columns = {"a": 0, "b": 1, "c": 2, "d": 3, "e": 4, "f": 5, "g": 6, "h": 7}

        y = columns[position[0]]
        x = int(position[1]) - 1

        return x, y

    @staticmethod
    def convert_coordinate_to_position(coordinate):
        columns = {0:"a", 1: "b", 2: "c", 3: "d", 4: "e", 5: "f", 6: "g", 7: "h"}
        y = columns[coordinate[1]]
        x = int(coordinate[0]) + 1
        return f"{y}{x}"

    def place_piece(self, piece, position):
        x, y = self.convert_position_to_coordinate(position)
        self.grid[x][y] = piece
        piece.current_position = (x, y)

    def place_piece_by_position(self, position: Tuple[int, int], piece: Optional[Piece]):
        self.grid[position[0]][position[1]] = piece

    def get_piece_by_position(self, position: Tuple[int, int]) -> Optional[Piece]:
        if self.grid[position[0]][position[1]] is None:
            return None
        else:
            return self.grid[position[0]][position[1]]

    def get_king_pos(self, colour: PieceColour) -> Tuple[int, int]:
        # assumes that there is definitely a king in the board
        for i in range(8):
            for j in range(8):
                piece = self.grid[i][j]
                if piece is not None:
                    if piece.colour == colour and isinstance(piece, King):
                        return i, j
        return 0, 0

    def has_legal_moves(self, colour: PieceColour) -> bool:
        for piece in self.get_all_pieces_by_colour(colour):
            if piece.legal_moves(self):
                return True
        return False

    @staticmethod
    def check_if_move_is_legal(input_position: Tuple[int, int], possible_moves: Set[Tuple[int, int]]):
        return input_position in possible_moves

    def check_if_king_is_in_check(self, colour: PieceColour, king_pos: Tuple[int, int]):
        for i in range(8):
            for j in range(8):
                piece = self.grid[i][j]
                if piece is not None and piece.colour != colour:
                    possible_moves_for_piece = piece.raw_moves(self)
                    if king_pos in possible_moves_for_piece:
                        return True
        return False

    def is_checkmate(self, colour):
        king_pos = self.get_king_pos(colour)
        king = self.grid[king_pos[0]][king_pos[1]]
        if king is None:
            return True
        possible_moves_for_king = king.legal_moves(self)

        # For king moves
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
                piece = self.grid[i][j]
                if piece is not None and piece.colour == colour and not isinstance(piece, King):
                    possible_moves_for_block_piece = self.grid[i][j].legal_moves(self)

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

    def is_stalemate(self, colour):
        king_pos = self.get_king_pos(colour)
        if not self.check_if_king_is_in_check(colour, king_pos) and not self.has_legal_moves(colour):
            return True
        else:
            return False

    def set_everything_as_moved(self):
        for i in range(8):
            for j in range(8):
                if self.grid[i][j]:
                    self.grid[i][j].moved = True

    def set_position_as_moved(self, position):
        coord = self.convert_position_to_coordinate(position)
        self.grid[coord[0]][coord[1]].moved = True