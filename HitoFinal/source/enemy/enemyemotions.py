import pygame
from HITO4.source.enemy.enemy import Enemy

class EnemyEmotions(Enemy):
    def __init__(self, x, y, image):
        super().__init__(x, y, 1.5, 0, image)

    def draw(self, screen):
        super().draw(screen)

    def update(self, guardian):
        super().update(guardian)

