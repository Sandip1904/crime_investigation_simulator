import pygame

class Label:
    def __init__(self, text: str, font: pygame.font.Font, color=(255,255,255)):
        self.text = text
        self.font = font
        self.color = color
        self.surface = font.render(text, True, color)
        self.rect = self.surface.get_rect()

    def set_text(self, text):
        self.text = text
        self.surface = self.font.render(text, True, self.color)
        self.rect = self.surface.get_rect()

    def render(self, screen, pos):
        self.rect.topleft = pos
        screen.blit(self.surface, pos)