import pygame
from HITO4.source.game_object.game_object import GameObject



class Enemy(GameObject):
    __slots__ = ['vel_y', 'vel_x']#

    def __init__(self, x, y, vel_x, vel_y, image):
        super().__init__(x, y, 35, 35, image) # alto y ancho de la imagen d e los enemigos
        self.vel_x = vel_x  # Velocidad en el eje x
        self.vel_y = vel_y  # Velocidad en el eje y

    def draw(self, screen): # Herendan la forma de dibujar(representar) - llama y dibuja los objetos, enemygo
        super().draw(screen)

    def update(self, guardian):
        # Las imágenes del enemigo se vuelven más pequeñas a medida que el nivel del guardián y la dificultad aumentan.
        self.images = [pygame.transform.scale(img, (self.width - guardian.level - guardian.difficulty_num[guardian.difficulty]*1.5, self.height - guardian.level * 2 - guardian.difficulty_num[guardian.difficulty] * 1.5)) for img in self.original_img]
        mouse_x, mouse_y = pygame.mouse.get_pos()

        # Calcular la distancia entre el centro del guardian y el mouse
        center_x = self.x + self.width // 2
        center_y = self.y + self.height // 2
        delta_x = center_x - mouse_x
        delta_y = center_y - mouse_y
        # para q el enemigo no se salga de los limites de pantatalla - ejex
        distance = (delta_x ** 2 + delta_y ** 2) ** 0.5 # distancia calculada usando teorema de pitaágoras
        if self.x > 475 or self.x < 0:
            self.vel_x = -self.vel_x
        # Si la distancia es menor o igual a 25 píxeles, mover el guardian en la dirección opuesta
        if distance <= 82:
        #calcular la dirección de  direction_x y direction_y
            if distance > 0:
                # Normalizar el vector de dirección
                direction_x = delta_x / distance
                direction_y = delta_y / distance

                # Establecer la velocidad del guardian en la dirección opuesta al mouse
                self.vel_x += direction_x
                self.vel_y += direction_y

        # Mover el guardian según su velocidad
        self.x += self.vel_x * (1 + guardian.level*0.2 + guardian.difficulty_num[guardian.difficulty]*0.2)
        self.y += self.vel_y * (1 + guardian.level*0.2 + guardian.difficulty_num[guardian.difficulty]*0.2)

        self.update_image()


