import pygame
from typing import Tuple, Callable

class Button:
    def __init__(self, rect: pygame.Rect, text: str, font: pygame.font.Font,
                 callback: Callable, color=(60,60,80), hover_color=(90,90,120)):
        self.rect = rect
        self.text = text
        self.font = font
        self.callback = callback
        self.color = color
        self.hover_color = hover_color
        self.hovered = False

    def handle_event(self, event):
        if event.type == pygame.MOUSEMOTION:
            self.hovered = self.rect.collidepoint(event.pos)
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.hovered:
                self.callback()

    def render(self, screen):
        color = self.hover_color if self.hovered else self.color
        pygame.draw.rect(screen, color, self.rect, border_radius=5)
        text_surf = self.font.render(self.text, True, (255,255,255))
        text_rect = text_surf.get_rect(center=self.rect.center)
        screen.blit(text_surf, text_rect)