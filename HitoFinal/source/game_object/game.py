
import pygame
from HITO4.source.utils.mensajes import Mensaje
from HITO4.source.components.menu import Menu
from HITO4.source.components.difficulty import Difficulty
from HITO4.source.game_object.game_screen import GameScreen
from HITO4.source.components.screen_score import Screenscore

# tamaño de la pantalla
ancho = 500 #height
alto = 700 # Widch

class Game:
    def __init__(self):
        # musica:
        pygame.init()
        pygame.mixer.init()
        pygame.mixer.music.load("./music/play.mp3")
        pygame.mixer.music.play(-1)

        self.screen = pygame.display.set_mode((ancho, alto))
        pygame.display.set_caption("Guardián de la Mente")
        self.clock = pygame.time.Clock() #Establecer tiempo
        self.running = True # para continuar el bucle
        self.menu = Menu(self.screen)
        self.difficulty = Difficulty(self.screen)
        self.game_screen = GameScreen(self.screen)
        self.Ss = Screenscore(self.screen)


    #BUCLE
    def run(self):
        while self.running: # si es true empieza el bucle del juego
            self.mensajes = Mensaje(self.screen, self.game_screen.guardian)
            for event in pygame.event.get(): # evento
                if event.type == pygame.QUIT or self.menu.get_exit(): # en el momento q detecte cierra el juego
                    self.running = False # el bucle se detiene

            self.update() #actualizar
            self.draw()#dibujar
            self.clock.tick(60)# para limitar la canridad de iimagenes q puede aver x segundo

    def update(self):
        if not self.menu.get_menu_finished():
            self.menu.update()
        elif not self.difficulty.get_difficulty_finished():
            self.difficulty.update()
        elif not self.game_screen.get_game_finished():
            self.game_screen.update()
        else:
            self.Ss.update()

    def draw(self):
        if self.game_screen.guardian.level > 6:
            self.game_screen.game_finished = True
        if not self.menu.get_menu_finished():
            self.menu.draw()
        elif not self.difficulty.get_difficulty_finished():
            self.difficulty.draw()
            self.game_screen.guardian.add_difficulty(self.difficulty.get_difficulty())
        elif not self.game_screen.get_game_finished():
            self.game_screen.draw()
            self.game_screen.draw_mesage(self.mensajes)
        else:
            self.Ss.draw(self.game_screen.guardian, self.game_screen.personaje)
            if self.Ss.get_score_finished():
                self.game_screen.game_finished = False
                self.difficulty.difficulty_finished = False
                self.difficulty.difficulty = None
                self.menu.menu_finished = False
                self.game_screen.set_game()
                self.Ss.Regresar = False

        pygame.display.flip()# cambio de pantalla

    def quit(self):
        pygame.quit()


