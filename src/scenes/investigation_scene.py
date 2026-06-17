"""Main gameplay scene combining crime scene, evidence, suspects, etc."""
import pygame
from src.engine.scene import Scene
from src.ui.button import Button
from src.ui.label import Label
from src.systems.case_generator import Case
from src.evidence.evidence import Evidence
from src.systems.suspect import Suspect
from src.systems.witness import Witness
from src.database.db_manager import DatabaseManager
from datetime import datetime

class InvestigationScene(Scene):
    def __init__(self, game, case: Case):
        super().__init__(game)
        self.case = case
        self.font = self.game.asset_loader.load_font("default.ttf", 24)
        self.small_font = self.game.asset_loader.load_font("default.ttf", 18)
        self.db = self.game.db
        self.collected_evidence = []
        self.selected_suspect = None
        self.interrogation_result = ""
        # UI panels
        self.info_panel = pygame.Rect(20, 20, 400, 300)
        self.evidence_panel = pygame.Rect(450, 20, 400, 300)
        self.suspect_panel = pygame.Rect(20, 340, 400, 300)
        self.actions_panel = pygame.Rect(450, 340, 400, 300)
        self.buttons = [
            Button(pygame.Rect(500, 600, 280, 40), "Collect Evidence", self.font, self.collect_evidence),
            Button(pygame.Rect(500, 650, 280, 40), "Interrogate Suspect", self.font, self.interrogate),
            Button(pygame.Rect(800, 600, 200, 40), "Forensic Lab", self.font, self.open_forensic),
            Button(pygame.Rect(800, 650, 200, 40), "Case Report", self.font, self.case_report),
            Button(pygame.Rect(1050, 600, 200, 40), "Notebook", self.font, self.open_notebook),
            Button(pygame.Rect(1050, 650, 200, 40), "Main Menu", self.font, self.back_to_menu)
        ]
        self._load_case_data()

    def _load_case_data(self):
        # Store evidence items from case generator
        self.available_evidence = [Evidence(id=0, case_id=self.case.case_id, etype=e.etype,
                                            description=e.description, location=e.location,
                                            collection_time=datetime.now().isoformat())
                                   for e in self.case.evidence_list]
        # Create suspect objects
        self.suspects = [Suspect(**s.__dict__) for s in self.case.suspects]
        self.witnesses = [Witness(**w.__dict__) for w in self.case.witnesses]

    def collect_evidence(self):
        if self.available_evidence:
            ev = self.available_evidence.pop(0)
            self.collected_evidence.append(ev)
            self.db.add_evidence(ev.case_id, ev.etype, ev.description, ev.location, ev.collection_time)
            self.game.statistics.increment("evidence_collected")
            self.game.achievements.unlock("first_evidence")
        else:
            self.interrogation_result = "No more evidence here."

    def interrogate(self):
        if self.suspects and not self.selected_suspect:
            self.selected_suspect = self.suspects[0]
            self.interrogation_result = self.selected_suspect.respond("Friendly", False)
            self.game.statistics.increment("interrogations")
        elif self.selected_suspect:
            self.interrogation_result = self.selected_suspect.respond("Logical", True)

    def open_forensic(self):
        # Switch to forensic scene (simplified: update result in place)
        from src.scenes.forensic_scene import ForensicScene
        self.game.change_scene(ForensicScene(self.game, self))

    def case_report(self):
        from src.scenes.case_report_scene import CaseReportScene
        self.game.change_scene(CaseReportScene(self.game, self.case, self.collected_evidence))

    def open_notebook(self):
        from src.scenes.notebook_scene import NotebookScene
        self.game.change_scene(NotebookScene(self.game, self.case, self.collected_evidence))

    def back_to_menu(self):
        from src.scenes.menu_scene import MenuScene
        self.game.player_data["active_case"] = self.case.__dict__
        self.game.change_scene(MenuScene(self.game))

    def handle_events(self, events):
        for event in events:
            for btn in self.buttons:
                btn.handle_event(event)

    def update(self, dt):
        pass

    def render(self, screen):
        screen.fill((25,25,35))
        # Info panel
        pygame.draw.rect(screen, (40,40,50), self.info_panel, border_radius=8)
        Label(f"Case: {self.case.title}", self.small_font).render(screen, (30, 30))
        Label(f"Type: {self.case.case_type}  Difficulty: {self.case.difficulty}", self.small_font).render(screen, (30, 60))
        Label(f"Description: {self.case.description}", self.small_font, (200,200,200)).render(screen, (30, 90))
        # Evidence
        pygame.draw.rect(screen, (40,40,50), self.evidence_panel, border_radius=8)
        Label("Collected Evidence:", self.font).render(screen, (460, 30))
        y = 60
        for ev in self.collected_evidence[-5:]:
            Label(f"- {ev.etype}: {ev.description[:40]}", self.small_font).render(screen, (460, y))
            y += 25
        # Suspects
        pygame.draw.rect(screen, (40,40,50), self.suspect_panel, border_radius=8)
        Label("Suspects:", self.font).render(screen, (30, 350))
        y_s = 380
        for s in self.suspects:
            Label(f"{s.name} ({s.occupation})", self.small_font).render(screen, (30, y_s))
            y_s += 25
        # Interrogation result
        if self.interrogation_result:
            Label(f"Result: {self.interrogation_result[:80]}", self.small_font, (255,255,0)).render(screen, (30, 600))
        # Buttons
        for btn in self.buttons:
            btn.render(screen)