
import pygame
import random
from HITO4.source.enemy.enemy import Enemy
from HITO4.source.enemy.enemyemotions import EnemyEmotions
from HITO4.source.enemy.enemythoughts import EnemyThoughts
from HITO4.source.components.pause import Paused
from HITO4.source.game_object.guardian import Guardian
from HITO4.source.game_object.personaje import Personaje


class GameScreen:
    def __init__(self, screen,):
        self.fondo = pygame.transform.scale(pygame.image.load('./imagenes/fondo.jpg'), (screen.get_width(), screen.get_height()))
        self.screen = screen
        self.y = screen.get_height()
        self.x = screen.get_width()
        self.alto_ = 0 # para subir la pantalla -> indicara cambio posicion de pantalla
        self.guardian = Guardian(self.x // 2 - 25, self.y * 0.7, [pygame.image.load(f'imagenes/guardian{i}.png') for i in range(1, 6)]) #posición inicial del guadian
        self.personaje = Personaje(self.x // 2 - 25, int(self.y * 0.8), [pygame.image.load(f'imagenes/play{i}.png') for i in range(1, 22)])
        self.enemies = [] # aun no se añade a la lista
        self.game_finished = False # indicar si ha terminado el juego
        self.paused = Paused(self.screen) # gestiona las pausas del juego

    def get_game_finished(self):
        return self.game_finished

    def set_game(self):
        self.personaje.set_personaje()
        self.enemies = []
        self.alto_ = 0
        self.guardian.set_guardian()


    def update(self):
        if not self.paused.get_paused():
            if self.alto_ % (self.y // 12) == 0: # actualizar posicion de imagen
                self.guardian.score += 1
            if (self.alto_ + 1) % (self.y * 3) == 0:#  sube de nivel cuando termina de bajar la 3cera pantalla
                self.guardian.level += 1 # sube de nivel desde 1
            if self.alto_ % (60/(1+self.guardian.level)) == 0:
                #AGREGAR ENEMIGO
                if self.guardian.score % 36 < 12: # con append añade enemigos (simplemente cambias el rango de aparicion)
                    self.enemies.append(Enemy(random.choice(range(self.x)), 0, 2, 1, [pygame.image.load(f'imagenes/enemigo{i}.png') for i in range(1, 6)]))
                elif self.guardian.score % 36 > 23: # aparezca el enemigo despues de 23 de puntuacion (36+12)
                    self.enemies.append(EnemyEmotions(random.choice([0, self.x-40]), random.choice(range(self.personaje.y-60, self.personaje.y+60)), [pygame.image.load(f'imagenes/emotion{i}.jpg') for i in range(1, 41)]))
                else:
                    n = random.choice(range(1,4)) # elegir imagen de manera aleaatoria thought xq hay 3 tipos de pensamiento
                    self.enemies.append(EnemyThoughts(random.choice(range(self.x//2 - 80, self.x//2 + 80)), 0, [pygame.image.load(f'imagenes/thought{n}_{i}.png') for i in range(1, 14)]))
            self.guardian.update()
            self.personaje.update()
            for enemy in self.enemies: #Recorre tdos los enemigos y pregunta si es q hay colision entre el enemy y personaje
                enemy.update(self.guardian)
            for enemy in self.enemies:
                if not self.personaje.death and self.check_collision(enemy, self.personaje):
                    self.personaje.collect()
                    self.game_finished = True
                    break
        self.paused.update()

    def draw(self):
        alto_ = self.alto_ % self.y
        self.screen.blit(self.fondo, (0, alto_ - self.y)) # dibuja la pantalla
        if not self.paused.get_paused():
            if alto_ < self.y: # si ese Y es negativo se imprime 2da imgen de pantalla para dar ilusion de q esta bajando
                self.screen.blit(self.fondo, (0, alto_))
            self.alto_ += 1
            for enemy in self.enemies: # recore todos los enemigos
                enemy.draw(self.screen)
            self.personaje.draw(self.screen)
        self.paused.draw()

    def draw_mesage(self, mensajes): # dibuja mensajes en la pantalla
        if self.guardian.score % 36 > 18 and self.guardian.score % 36 < 24:
            rect_color = (255, 255, 255)  # Color blanco
            white_rect = pygame.Surface((self.x, 70))
            white_rect.fill(rect_color)
            self.screen.blit(white_rect, (0, self.y - 70))
            self.screen.blit(*mensajes.frase)
        self.screen.blit(*mensajes.nivel)
        self.screen.blit(*mensajes.score)
        self.guardian.draw(self.screen)

    def check_collision(self, obj1, obj2): # comprueba si es que hay colision con el persosnaje y enemigo
        return pygame.Rect(obj1.x, obj1.y, obj1.width, obj1.height).colliderect(
            pygame.Rect(obj2.x, obj2.y, obj2.width, obj2.height))
