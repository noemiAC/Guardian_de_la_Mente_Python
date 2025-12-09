import pygame
from HITO4.source.components.button import Button



# BOTONES PLAY Y EXIT
class Menu:
    def __init__(self, screen):
        self.fondo = pygame.transform.scale(pygame.image.load('./imagenes/pantalla_principal.png'), (screen.get_width(), screen.get_height()))
        self.screen = screen
        self.y = screen.get_height()
        self.x = screen.get_width()
        self.button_play = Button((self.x // 2) -100, self.y * 0.6, "PLAY") # objeto de la clse Button
        self.menu_finished = False # boton Jugar ha sido presionado
        self.exit = False
        self.button_exit = Button((self.x // 2) - 100, self.y * 0.7, "EXIT")  
    def get_menu_finished(self):
        return self.menu_finished # obtener el valor booleano de menu

    def get_exit(self):
        return self.exit # obtener el valor booleano de menu

    def update(self):
        if self.button_play.clicked: # si el boton play es tocado, cambiar menu a True
            self.menu_finished = True
        if self.button_exit.clicked: # si el boton play es tocado, cambiar menu a True
            self.exit = True
        self.button_play.update()
        self.button_exit.update()

    def draw(self):
        self.screen.blit(self.fondo, (0, 0))
        self.button_play.draw(self.screen)
        self.button_exit.draw(self.screen)