"""Detective notebook with search."""
import pygame
from src.engine.scene import Scene
from src.ui.button import Button
from src.ui.label import Label
from src.ui.text_input import TextInput

class NotebookScene(Scene):
    def __init__(self, game, case, evidence_list):
        super().__init__(game)
        self.case = case
        self.evidence_list = evidence_list
        self.font = game.asset_loader.load_font("default.ttf", 20)
        self.notes = []
        self.search_input = TextInput(pygame.Rect(100, 100, 400, 30), self.font, "Search notes...")
        self.buttons = [
            Button(pygame.Rect(100, 150, 200, 40), "Add Note", self.font, self.add_note),
            Button(pygame.Rect(800, 650, 150, 40), "Back", self.font, self.back)
        ]

    def add_note(self):
        self.notes.append(self.search_input.text)
        self.search_input.text = ""

    def back(self):
        from src.scenes.investigation_scene import InvestigationScene
        # Reconstruct InvestigationScene
        inv = InvestigationScene(self.game, self.case)
        inv.collected_evidence = self.evidence_list
        self.game.change_scene(inv)

    def handle_events(self, events):
        for event in events:
            self.search_input.handle_event(event)
            for btn in self.buttons:
                btn.handle_event(event)

    def update(self, dt):
        pass

    def render(self, screen):
        screen.fill((20,20,30))
        Label("DETECTIVE NOTEBOOK", self.font, (255,200,0)).render(screen, (400, 20))
        self.search_input.render(screen)
        y = 200
        for note in self.notes:
            Label(note, self.font).render(screen, (100, y))
            y += 30
        for btn in self.buttons:
            btn.render(screen)