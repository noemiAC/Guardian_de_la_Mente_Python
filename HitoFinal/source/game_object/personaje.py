import pygame
from HITO4.source.game_object.game_object import GameObject

class Personaje(GameObject):
    __slots__ = ['death']#morir

    def __init__(self, x, y, images):
        super().__init__(x, y, 80, 80, images)
        self.death = False

    def set_personaje(self):
        self.death = False

    def draw(self, screen):
        if not self.death:
            super().draw(screen)

    def collect(self):
        self.death = True

    def update(self):
        self.update_image()
