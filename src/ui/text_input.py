import pygame

class TextInput:
    def __init__(self, rect: pygame.Rect, font: pygame.font.Font, placeholder=""):
        self.rect = rect
        self.font = font
        self.text = ""
        self.placeholder = placeholder
        self.active = False

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            self.active = self.rect.collidepoint(event.pos)
        if self.active and event.type == pygame.KEYDOWN:
            if event.key == pygame.K_BACKSPACE:
                self.text = self.text[:-1]
            elif event.key == pygame.K_RETURN:
                self.active = False
            else:
                self.text += event.unicode

    def render(self, screen):
        pygame.draw.rect(screen, (70,70,70), self.rect, 2)
        if self.active or self.text:
            surf = self.font.render(self.text, True, (255,255,255))
        else:
            surf = self.font.render(self.placeholder, True, (150,150,150))
        screen.blit(surf, (self.rect.x+5, self.rect.y+5))