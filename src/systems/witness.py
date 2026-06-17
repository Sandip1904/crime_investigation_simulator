from dataclasses import dataclass

@dataclass
class Witness:
    name: str
    reliability: float
    statement: str

    def get_statement(self) -> str:
        """Return statement, modified by reliability."""
        if self.reliability > 0.8:
            return f"{self.name}: I clearly remember: {self.statement}"
        elif self.reliability > 0.5:
            return f"{self.name}: I think: {self.statement}"
        else:
            return f"{self.name}: I'm not sure, but: {self.statement}"