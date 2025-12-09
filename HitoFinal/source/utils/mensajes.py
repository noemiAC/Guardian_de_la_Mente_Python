import pygame
class Mensaje:
    negro = (0, 0, 0) # almacena el color negro en formato RGB
    def __init__(self, pantalla, guardian):
        self.nivel = self.crear(f"Nivel: {guardian.level}", 28, Mensaje.negro,(40, 30))
        self.score = self.crear(f"Score: {guardian.score}", 28, Mensaje.negro, (40, 55))
        self.frases = ['Eres más fuerte de lo que crees.', 'Respira, sigue adelante.', 'No te rindas','No estás solo.',
                       'Todo mejora con el tiempo.','Cree en tu fortaleza.','La oscuridad no dura para siempre.','Eres valiente.']
        self.frase = self.crear(self.frases[(guardian.score-7) //18], 40, Mensaje.negro, (pantalla.get_rect().width //2, pantalla.get_rect().height-50))
    def crear(self, text_ini, tamaño, color, size):
        fuente = pygame.font.SysFont(None, tamaño)
        texto = fuente.render(text_ini, True, color)
        mensaje = texto.get_rect(center=size)
        return texto, mensaje


