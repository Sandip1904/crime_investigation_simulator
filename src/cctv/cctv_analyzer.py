"""CCTV footage analysis simulation."""
import pygame
from typing import List

class CCTVFootage:
    def __init__(self):
        self.frames = ["frame1", "frame2", "frame3"]  # placeholder
        self.current_frame = 0

    def play(self):
        self.current_frame = (self.current_frame + 1) % len(self.frames)

    def pause(self):
        pass

    def zoom(self):
        pass

    def render(self, screen, font):
        screen.blit(font.render("CCTV Footage - Frame " + str(self.current_frame+1), True, (255,255,255)), (50, 50))
        # Draw a placeholder rectangle
        pygame.draw.rect(screen, (50,50,50), (200, 150, 400, 300))
        screen.blit(font.render("[Person detected]", True, (0,255,0)), (250, 200))