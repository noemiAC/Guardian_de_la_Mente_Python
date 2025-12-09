import pygame
from HITO4.source.game_object.game_object import GameObject

class Guardian(GameObject):
    __slots__ = ['level', 'score']

    def __init__(self, x, y, image):
        super().__init__(x, y, 80, 80, image) # para inicializar la posición, tamaño e imagen del guardián.
        self.level = 1 # inicial el nivel de guardian en 1
        self.score = 0 # puntuacion del guardian empieza de 0

    def draw(self, screen):
        super().draw(screen)

    def set_guardian(self): #Restable nivel,...
        self.level = 1
        self.score = 0
        self.image = pygame.transform.scale(self.image,(50, 50))

    def update(self):
        self.image = pygame.transform.scale(self.image, (self.width + self.level*2 - self.difficulty_num[self.difficulty]*1.5, self.height + self.level*2 - self.difficulty_num[self.difficulty]*1.5))
        mouse_x, mouse_y = pygame.mouse.get_pos()

        self.x = mouse_x - self.width // 2
        self.y = mouse_y - self.height // 2

        self.update_image()