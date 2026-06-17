"""CCTV analysis scene."""
import pygame
from src.engine.scene import Scene
from src.ui.button import Button
from src.ui.label import Label
from src.cctv.cctv_analyzer import CCTVFootage

class CCTVScene(Scene):
    def __init__(self, game, parent):
        super().__init__(game)
        self.parent = parent
        self.font = game.asset_loader.load_font("default.ttf", 24)
        self.footage = CCTVFootage()
        self.buttons = [
            Button(pygame.Rect(50, 600, 100, 40), "Play", self.font, self.footage.play),
            Button(pygame.Rect(160, 600, 100, 40), "Pause", self.font, self.footage.pause),
            Button(pygame.Rect(270, 600, 100, 40), "Zoom", self.font, self.footage.zoom),
            Button(pygame.Rect(400, 600, 200, 40), "Back", self.font, self.back)
        ]

    def back(self):
        self.game.change_scene(self.parent)

    def handle_events(self, events):
        for event in events:
            for btn in self.buttons:
                btn.handle_event(event)

    def update(self, dt):
        pass

    def render(self, screen):
        screen.fill((15,15,25))
        self.footage.render(screen, self.font)
        for btn in self.buttons:
            btn.render(screen)