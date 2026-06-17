"""DNA comparison simulation."""
import random

class DNAAnalysis:
    @staticmethod
    def generate_profile() -> str:
        return ''.join(random.choices("ATCG", k=16))

    @staticmethod
    def compare(profile1: str, profile2: str) -> float:
        if len(profile1) != len(profile2):
            return 0.0
        matches = sum(1 for a, b in zip(profile1, profile2) if a == b)
        return matches / len(profile1) * 100