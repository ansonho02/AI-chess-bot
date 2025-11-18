import random
from typing import Tuple

from boards import Board
from models import PieceColour
from strategies.strategy import Strategy


class RandomStrategy(Strategy):
    def best_move(self, board: Board, colour: PieceColour) -> Tuple[Tuple[int, int], Tuple[int, int]]:
        pieces = board.get_all_pieces_by_colour(colour)

        # filter out any pieces that don't have legal moves
        pieces_moves = self.all_pieces_with_moves(pieces, board)

        random_move_index = random.randint(0, len(pieces_moves) - 1)
        (chosen_piece, chosen_move) = pieces_moves[random_move_index]

        return chosen_piece.current_position, chosen_move


