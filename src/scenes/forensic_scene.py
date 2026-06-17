"""Forensic laboratory mini-games."""
import pygame
from src.engine.scene import Scene
from src.ui.button import Button
from src.ui.label import Label
from src.forensic.fingerprint import FingerprintAnalysis
from src.forensic.dna import DNAAnalysis
from src.forensic.weapon_analysis import WeaponAnalysis
from src.forensic.digital_forensics import DigitalForensics

class ForensicScene(Scene):
    def __init__(self, game, investigation_scene):
        super().__init__(game)
        self.inv_scene = investigation_scene
        self.font = game.asset_loader.load_font("default.ttf", 24)
        self.analysis_result = ""
        self.active_test = None
        self.buttons = [
            Button(pygame.Rect(100, 100, 250, 50), "Fingerprint Match", self.font, lambda: self.run_test("fingerprint")),
            Button(pygame.Rect(100, 170, 250, 50), "DNA Analysis", self.font, lambda: self.run_test("dna")),
            Button(pygame.Rect(100, 240, 250, 50), "Weapon Analysis", self.font, lambda: self.run_test("weapon")),
            Button(pygame.Rect(100, 310, 250, 50), "Digital Forensics", self.font, lambda: self.run_test("digital")),
            Button(pygame.Rect(100, 400, 250, 50), "Back to Investigation", self.font, self.back)
        ]

    def run_test(self, test_type):
        self.active_test = test_type
        if test_type == "fingerprint":
            known = FingerprintAnalysis.generate_pattern()
            sample = FingerprintAnalysis.generate_pattern()
            match = FingerprintAnalysis.compare(known, sample)
            self.analysis_result = f"Fingerprint match: {match:.1f}% similar."
        elif test_type == "dna":
            p1 = DNAAnalysis.generate_profile()
            p2 = DNAAnalysis.generate_profile()
            match = DNAAnalysis.compare(p1, p2)
            self.analysis_result = f"DNA match: {match:.1f}%."
        elif test_type == "weapon":
            result = WeaponAnalysis.analyze("knife", "stab wound")
            self.analysis_result = f"Weapon matches wound: {result}"
        elif test_type == "digital":
            data = DigitalForensics.analyze_device("phone")
            self.analysis_result = str(data)

    def back(self):
        self.game.change_scene(self.inv_scene)

    def handle_events(self, events):
        for event in events:
            for btn in self.buttons:
                btn.handle_event(event)

    def update(self, dt):
        pass

    def render(self, screen):
        screen.fill((20,20,30))
        Label("FORENSIC LABORATORY", self.font, (255,200,0)).render(screen, (400, 20))
        for btn in self.buttons:
            btn.render(screen)
        if self.analysis_result:
            Label(self.analysis_result, self.font, (0,255,0)).render(screen, (400, 500))