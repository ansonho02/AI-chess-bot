from abc import ABC, abstractmethod
from typing import Tuple, Set

import pygame

from models import PieceColour, PieceName


class Piece(ABC):
    def __init__(self, colour: PieceColour, name: PieceName, starting_position: Tuple[int, int]):
        # default variables
        self.name = name
        self.colour = colour
        self.starting_position = starting_position
        self.current_position = starting_position
        self.moved = False

        # pygame variables
        self.image = None

    def __str__(self):
        return f'{str(self.colour)} {str(self.name)}'

    @abstractmethod
    def raw_moves(self, board) -> Set[Tuple[int, int]]:
        raise NotImplementedError('raw_moves function not implemented')

    @abstractmethod
    def legal_moves(self, board) -> Set[Tuple[int, int]]:
        raise NotImplementedError('legal_moves function not implemented')

    def draw(self, screen):
        piece_image = pygame.image.load(self.image)
        screen.blit(piece_image, self.scale())

    def scale(self):
        """Converts current position into pygame co-ordinate system"""
        y, x = self.current_position[0], self.current_position[1]
        return 0.5 + 60 * x, 0.5 + 60 * (7 - y)
