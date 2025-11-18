from abc import ABC, abstractmethod
from typing import Tuple, List

from boards import Board
from models import PieceColour
from pieces import Piece


class Strategy(ABC):

    @staticmethod
    def all_pieces_with_moves(pieces: List[Piece], board: Board) -> List[Tuple[Piece, Tuple[int, int]]]:
        piece_moves = []
        for piece in pieces:
            moves = piece.legal_moves(board)
            for move in moves:
                piece_moves.append((piece, move))
        return piece_moves

    @abstractmethod
    def best_move(self, board: Board, colour: PieceColour) -> Tuple[Tuple[int, int], Tuple[int, int]]:
        raise NotImplementedError('best_move() function not implemented')
