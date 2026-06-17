"""Simplified fingerprint matching minigame."""
import random
from typing import List, Tuple
import pygame

class FingerprintAnalysis:
    @staticmethod
    def generate_pattern() -> List[str]:
        patterns = ["loop", "whorl", "arch"]
        return [random.choice(patterns) for _ in range(6)]

    @staticmethod
    def compare(known: List[str], sample: List[str]) -> float:
        """Return similarity percentage."""
        matches = sum(1 for k, s in zip(known, sample) if k == s)
        return matches / len(known) * 100

    @staticmethod
    def render_analysis(screen: pygame.Surface, font, known, sample, result):
        # Minimal visual representation
        y = 200
        screen.blit(font.render("Fingerprint Analysis", True, (255,255,255)), (100, 100))
        screen.blit(font.render(f"Known pattern: {known}", True, (200,200,200)), (100, y))
        screen.blit(font.render(f"Sample pattern: {sample}", True, (200,200,200)), (100, y+30))
        screen.blit(font.render(f"Match: {result:.1f}%", True, (0,255,0)), (100, y+60))