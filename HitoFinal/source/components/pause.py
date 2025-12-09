import pygame
from HITO4.source.components.button import Button


class Paused:
    def __init__(self, screen):
        self.screen = screen
        self.y = screen.get_height()
        self.x = screen.get_width()
        self.paused = False # boton Jugar ha sido presionado
        self.button_pause = Button(self.x*0.6, 40, 'PAUSE')
        self.button_reanudar = Button((self.x // 2) - 100, self.y * 0.6, 'RENEW')
        self.button_pause = Button(self.x * 0.8, 40, '| |', 40,40,3)

    def get_paused(self):
        return self.paused # obtener el valor booleano de menu_finished

    def update(self):
        if not self.get_paused():
            if self.button_pause.clicked: # si el boton play es tocado, cambiar paused a True
                self.paused = True
            self.button_pause.update()
        if self.get_paused():
            if self.button_reanudar.clicked:
                self.paused = False
            self.button_reanudar.update()

    def draw(self):
        if not self.get_paused():
            self.button_pause.draw(self.screen)
        if self.get_paused():
            self.button_reanudar.draw(self.screen)