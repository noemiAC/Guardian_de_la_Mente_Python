import pygame
from HITO4.source.components.button import Button


class Difficulty:
    def __init__(self, screen):
        self.fondo = pygame.transform.scale(pygame.image.load('./imagenes/fondo2.png'), (screen.get_width(), screen.get_height()))
        self.screen = screen # superficie de pantalla donde se dibujan los elemtos
        self.y = screen.get_height() # ancho
        self.x = screen.get_width()# alto
        # Objetos de la clase Button que representan los botones de selección de dificultad.
        self.easy_button = Button((self.x // 2) -100, self.y * 0.51, "EASY") #ubicacion de los bottones
        self.medium_button = Button((self.x // 2) - 100, self.y * 0.6, "MEDIUM")
        self.hard_button = Button((self.x // 2) - 100, self.y * 0.69, "HARD")
        self.very_hard_button = Button((self.x // 2) - 100, self.y * 0.78, "VERY HARD")
        self.difficulty_finished = False # boton Jugar ha sido presionado
        self.difficulty = None

    def get_difficulty_finished(self): #actualiza si se ha seleccionado una dificultad.
        return self.difficulty_finished # obtener el valor booleano de menu_finished

    def get_difficulty(self):#indica difficultad seleccionada
        return self.difficulty

    def update(self):
        #comprueba si se selcciono alguna dificultad
        if self.difficulty is not None:
            self.difficulty_finished = True
        # si el boton play es tocado, cambiar menu a True
        if self.easy_button.clicked:
            self.difficulty = 'easy'
        if self.medium_button.clicked:
            self.difficulty = 'medium'
        if self.hard_button.clicked:
            self.difficulty = 'hard'
        if self.very_hard_button.clicked:
            self.difficulty = 'very hard'
        self.easy_button.update()
        self.medium_button.update()
        self.hard_button.update()
        self.very_hard_button.update()

    # dibujar la pantalla de selección de dificultad y los botones:
    def draw(self):
        self.screen.blit(self.fondo, (0, 0))
        self.easy_button.draw(self.screen)
        self.medium_button.draw(self.screen)
        self.hard_button.draw(self.screen)
        self.very_hard_button.draw(self.screen)

