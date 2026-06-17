"""Generates procedural crime cases with suspects, witnesses, evidence."""
import random
import uuid
from dataclasses import dataclass, field
from typing import List
from datetime import datetime

@dataclass
class SuspectTemplate:
    name: str
    age: int
    occupation: str
    criminal_history: str
    relationship: str
    alibi: str
    motive: str
    stress_level: int
    truthfulness: float

@dataclass
class WitnessTemplate:
    name: str
    reliability: float
    statement: str

@dataclass
class EvidenceItem:
    etype: str
    description: str
    location: str

@dataclass
class Case:
    case_id: str
    case_type: str
    difficulty: str
    title: str
    description: str
    suspects: List[SuspectTemplate] = field(default_factory=list)
    witnesses: List[WitnessTemplate] = field(default_factory=list)
    evidence_list: List[EvidenceItem] = field(default_factory=list)
    solution: str = ""
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())

class CaseGenerator:
    CASE_TYPES = ["Murder", "Robbery", "Kidnapping", "Cyber Crime", "Fraud"]
    DIFFICULTIES = ["Easy", "Medium", "Hard", "Expert", "Realistic"]

    @staticmethod
    def generate(difficulty: str = "Medium") -> Case:
        case_type = random.choice(CaseGenerator.CASE_TYPES)
        case_id = str(uuid.uuid4())[:8]
        suspects = CaseGenerator._generate_suspects(case_type, difficulty)
        witnesses = CaseGenerator._generate_witnesses()
        evidence = CaseGenerator._generate_evidence(case_type)
        solution = f"The {case_type} was committed by {suspects[0].name}."
        title = f"The {random.choice(['Mysterious','Brutal','Puzzling'])} {case_type} Case"
        desc = f"Investigate a {case_type.lower()} that occurred last night. Collect evidence and interrogate suspects."
        return Case(
            case_id=case_id,
            case_type=case_type,
            difficulty=difficulty,
            title=title,
            description=desc,
            suspects=suspects,
            witnesses=witnesses,
            evidence_list=evidence,
            solution=solution
        )

    @staticmethod
    def _generate_suspects(case_type: str, difficulty: str) -> List[SuspectTemplate]:
        names = ["John Doe", "Jane Smith", "Robert Brown", "Emily Davis", "Michael Wilson"]
        occupations = ["Businessman", "Teacher", "Mechanic", "Artist", "Unemployed"]
        motives = ["Money", "Revenge", "Jealousy", "Cover-up", "Thrill"]
        suspects = []
        for i in range(random.randint(2, 4)):
            suspects.append(SuspectTemplate(
                name=random.choice(names),
                age=random.randint(20, 60),
                occupation=random.choice(occupations),
                criminal_history=random.choice(["None", "Minor theft", "Assault", "Fraud"]),
                relationship=random.choice(["Friend", "Colleague", "Stranger", "Relative"]),
                alibi=random.choice(["At home alone", "At work", "With friends", "Out of town"]),
                motive=random.choice(motives),
                stress_level=random.randint(1, 10),
                truthfulness=random.uniform(0.2, 1.0)
            ))
        return suspects

    @staticmethod
    def _generate_witnesses() -> List[WitnessTemplate]:
        return [WitnessTemplate(
            name=random.choice(["Neighbor", "Bystander", "Shopkeeper", "Taxi Driver"]),
            reliability=random.uniform(0.3, 1.0),
            statement="I saw something suspicious near the scene."
        ) for _ in range(random.randint(1, 3))]

    @staticmethod
    def _generate_evidence(case_type: str) -> List[EvidenceItem]:
        evidence = []
        if case_type == "Murder":
            evidence.append(EvidenceItem("Fingerprint", "Bloody fingerprint on door handle", "Living Room"))
            evidence.append(EvidenceItem("Weapon", "Kitchen knife", "Kitchen"))
            evidence.append(EvidenceItem("DNA", "Hair strand on victim's jacket", "Bedroom"))
        elif case_type == "Robbery":
            evidence.append(EvidenceItem("Footprint", "Muddy shoeprint near window", "Backyard"))
            evidence.append(EvidenceItem("CCTV", "Security footage from store", "Entrance"))
        elif case_type == "Kidnapping":
            evidence.append(EvidenceItem("Phone", "Victim's phone found in alley", "Alley"))
            evidence.append(EvidenceItem("Document", "Ransom note", "Mailbox"))
        elif case_type == "Cyber Crime":
            evidence.append(EvidenceItem("Computer", "Hacked laptop", "Office"))
            evidence.append(EvidenceItem("Digital", "USB drive with malware", "Desk"))
        elif case_type == "Fraud":
            evidence.append(EvidenceItem("Document", "Fake bank statement", "Office"))
            evidence.append(EvidenceItem("Transaction", "Suspicious wire transfer", "Bank"))
        return evidence