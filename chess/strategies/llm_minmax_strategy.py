import math
from typing import Tuple

from boards import Board
from models import PieceColour
from strategies import LLMStrategy, MinMaxStrategy
from strategies.strategy import Strategy


class LLMMinMaxStrategy(Strategy):
    def __init__(self, depth: int = 5, swap_count: int = 10, pick_top_x=10):
        self.depth = depth
        self.swap_count = swap_count
        self.pick_top_x = pick_top_x

    def swap_strategies(self, board: Board):
        count = 0
        for i in range(8):
            for j in range(8):
                piece = board.get_piece_by_position((i, j))
                if piece is not None:
                    count += 1

        if count >= self.swap_count:
            return True
        else:
            return False


    def choose_move(self, board, colour, top_moves):
        strat = MinMaxStrategy(top_moves=top_moves)
        if top_moves:
            best_move = strat.minmax(board, self.depth, colour, -math.inf, math.inf, True, [], choose_move=True)
        else:
            best_move = strat.minmax(board, self.depth, colour, -math.inf, math.inf, True, [], choose_move=False)

        return best_move

    def best_move(self, board: Board, colour: PieceColour) -> Tuple[Tuple[int, int], Tuple[int, int]]:
        if self.swap_strategies(board):
            strat = LLMStrategy()
            top_moves = strat.top_x_moves(board, colour, self.pick_top_x)
            best_move, best_score, best_trial_moves = self.choose_move(board, colour, top_moves)
        else:
            strat = MinMaxStrategy(self.depth)
            best_move = strat.best_move(board, colour)

        return best_move
