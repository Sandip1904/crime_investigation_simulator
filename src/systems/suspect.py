"""Suspect representation and interrogation responses."""
from dataclasses import dataclass

@dataclass
class Suspect:
    name: str
    age: int
    occupation: str
    criminal_history: str
    relationship: str
    alibi: str
    motive: str
    stress_level: int
    truthfulness: float

    def respond(self, approach: str, evidence_presented: bool) -> str:
        """Generate dynamic response based on interrogation approach."""
        if approach == "Friendly":
            if evidence_presented:
                return f"{self.name}: (nervous) Okay, I'll tell you what I know..."
            else:
                return f"{self.name}: I'm happy to help, detective."
        elif approach == "Aggressive":
            if evidence_presented:
                return f"{self.name}: (angry) This proves nothing!"
            else:
                return f"{self.name}: You can't intimidate me."
        elif approach == "Logical":
            if evidence_presented:
                return f"{self.name}: That evidence seems solid..."
            else:
                return f"{self.name}: Let's go over the facts."
        return f"{self.name}: I have nothing to say."