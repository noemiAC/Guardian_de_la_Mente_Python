import pygame
from HITO4.source.components.button import Button



class Screenscore:
    def __init__(self, screen):
        self.screen = screen
        self.y = screen.get_height()
        self.x = screen.get_width()
        self.fondo = pygame.transform.scale(pygame.image.load('./imagenes/fondo.jpg'),(self.x, self.y))
        self.button_regresar = Button((self.x // 2) -100, self.y * 0.6, "GO BACK") # objeto de la clase Button
        self.Regresar = False # boton Jugar ha sido presionado

    def get_score_finished(self):
        return self.Regresar # bool

    def update(self):
        if self.button_regresar.clicked: # si el boton play es tocado, cambiar menu a True
            self.Regresar = True
        self.button_regresar.update()

    def draw(self, guardian, personaje):
        self.screen.blit(self.fondo, (0, 0))
        fuente = pygame.font.SysFont(None, 42)
        if personaje.death:
            final = fuente.render("Has perdido, Vuelve a intentarlo!", True, (0, 0, 0))
        else:
            final = fuente.render("Felicidades, has ganado!", True, (0, 0, 0))
        texto = fuente.render("tu puntuacion ha sido de: " + str(guardian.score), True, (0, 0, 0))
        self.screen.blit(final, final.get_rect(center=(self.x//2, self.y//2 - 70)))
        self.screen.blit(texto, texto.get_rect(center=(self.x // 2, self.y // 2)))
        self.button_regresar.draw(self.screen)