"""Manages detective rank and reputation."""
from dataclasses import dataclass

@dataclass
class Rank:
    name: str
    min_rep: int

RANKS = [
    Rank("Rookie Detective", 0),
    Rank("Investigator", 20),
    Rank("Senior Investigator", 40),
    Rank("Detective Sergeant", 60),
    Rank("Detective Inspector", 80),
    Rank("Chief Detective", 100)
]

class ReputationManager:
    def __init__(self):
        self.reputation = 50  # start neutral
        self.experience = 0

    def adjust_reputation(self, delta: int):
        self.reputation = max(0, min(100, self.reputation + delta))

    def add_experience(self, xp: int):
        self.experience += xp

    def get_rank(self) -> str:
        current = RANKS[0].name
        for rank in RANKS:
            if self.reputation >= rank.min_rep:
                current = rank.name
        return current