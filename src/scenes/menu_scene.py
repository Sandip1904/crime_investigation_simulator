"""Main menu scene."""
import pygame
from src.engine.scene import Scene
from src.ui.button import Button
from src.ui.label import Label
from src.scenes.investigation_scene import InvestigationScene
from src.systems.case_generator import CaseGenerator

class MenuScene(Scene):
    def __init__(self, game):
        super().__init__(game)
        self.font = game.asset_loader.load_font("default.ttf", 32)
        self.title = Label("CRIME INVESTIGATION SIMULATOR", self.font, (255,200,0))
        self.buttons = [
            Button(pygame.Rect(500, 200, 280, 50), "New Investigation", self.font, self.new_game),
            Button(pygame.Rect(500, 270, 280, 50), "Continue Investigation", self.font, self.continue_game),
            Button(pygame.Rect(500, 340, 280, 50), "Load Save", self.font, self.load_game),
            Button(pygame.Rect(500, 410, 280, 50), "Statistics", self.font, self.show_stats),
            Button(pygame.Rect(500, 480, 280, 50), "Achievements", self.font, self.show_achievements),
            Button(pygame.Rect(500, 550, 280, 50), "Exit", self.font, self.game.quit)
        ]

    def new_game(self):
        case = CaseGenerator.generate()
        self.game.player_data["active_case"] = case.__dict__
        self.game.change_scene(InvestigationScene(self.game, case))

    def continue_game(self):
        if self.game.player_data.get("active_case"):
            case_data = self.game.player_data["active_case"]
            from src.systems.case_generator import Case
            case = Case(**case_data)
            self.game.change_scene(InvestigationScene(self.game, case))
        else:
            print("No active case to continue.")

    def load_game(self):
        # Placeholder: would show slot selection
        pass

    def show_stats(self):
        pass  # Could be expanded

    def show_achievements(self):
        pass

    def handle_events(self, events):
        for event in events:
            for btn in self.buttons:
                btn.handle_event(event)

    def update(self, dt):
        pass

    def render(self, screen):
        screen.fill((20,20,30))
        self.title.render(screen, (400, 100))
        for btn in self.buttons:
            btn.render(screen)