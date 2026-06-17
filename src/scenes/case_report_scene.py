"""Final case report and arrest decision."""
import pygame
from src.engine.scene import Scene
from src.ui.button import Button
from src.ui.label import Label

class CaseReportScene(Scene):
    def __init__(self, game, case, evidence):
        super().__init__(game)
        self.case = case
        self.evidence = evidence
        self.font = game.asset_loader.load_font("default.ttf", 24)
        self.buttons = [
            Button(pygame.Rect(400, 500, 200, 50), "Submit Report", self.font, self.submit),
            Button(pygame.Rect(650, 500, 200, 50), "Back", self.font, self.back)
        ]

    def submit(self):
        # Evaluate solution
        solved = len(self.evidence) >= 3  # simplified win condition
        if solved:
            self.game.reputation.adjust_reputation(10)
            self.game.statistics.increment("cases_solved")
            self.game.achievements.unlock("first_case")
            result = "Case Solved! Reputation increased."
        else:
            self.game.reputation.adjust_reputation(-5)
            self.game.statistics.increment("cases_failed")
            result = "Case remains unsolved. Reputation decreased."
        self.game.player_data["active_case"] = None
        # Return to menu after showing result
        from src.scenes.menu_scene import MenuScene
        self.game.change_scene(MenuScene(self.game))

    def back(self):
        from src.scenes.investigation_scene import InvestigationScene
        inv = InvestigationScene(self.game, self.case)
        inv.collected_evidence = self.evidence
        self.game.change_scene(inv)

    def handle_events(self, events):
        for event in events:
            for btn in self.buttons:
                btn.handle_event(event)

    def update(self, dt):
        pass

    def render(self, screen):
        screen.fill((20,20,30))
        Label("CASE REPORT", self.font, (255,200,0)).render(screen, (500, 50))
        y = 100
        for ev in self.evidence:
            Label(f"{ev.etype}: {ev.description}", self.font).render(screen, (100, y))
            y += 30
        for btn in self.buttons:
            btn.render(screen)