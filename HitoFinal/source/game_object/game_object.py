import pygame

class GameObject():
    __slots__ = ['x', 'y', 'width', 'height', 'original_img', 'image', 'current_image', 'images', 'last_update', 'frame_delay', 'difficulty', 'difficulty_num']

    def __init__(self, x, y, width, height, image):
        self.x = x
        self.y = y
        self.width = width #ancho int
        self.height = height #alto int
        self.original_img = image # lista de imagenes de acuerdo ala dificultad
        self.images = [pygame.transform.scale(img, (self.width, self.height)) for img in self.original_img]
        self.current_image = 0  # Índice de la imagen actual
        self.image = self.images[self.current_image]
        self.last_update = pygame.time.get_ticks() # estable un tiepo desde la ultima actualización (esto sirve para hacer cambios de la imagen)
        self.frame_delay = 50  # se cambia las imagenes mas rapido
        self.difficulty = None # str
        self.difficulty_num = {
            'easy': 0,
            'medium': 1,
            'hard': 3,
            'very hard': 6
        }

    def add_difficulty(self, difficulty):
        self.difficulty = difficulty

    def draw(self, screen):
        screen.blit(self.image, (self.x, self.y))

    def update_image(self):
        now = pygame.time.get_ticks()
        if now - self.last_update > self.frame_delay:
            self.current_image = (self.current_image + 1) % len(self.images)
            self.image = self.images[self.current_image]
            self.last_update = now
