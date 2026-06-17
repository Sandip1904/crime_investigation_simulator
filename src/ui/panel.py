import pygame

class Panel:
    def __init__(self, rect: pygame.Rect, color=(30,30,40), border_radius=10):
        self.rect = rect
        self.color = color
        self.border_radius = border_radius

    def render(self, screen):
        pygame.draw.rect(screen, self.color, self.rect, border_radius=self.border_radius)