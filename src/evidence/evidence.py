"""Evidence item dataclass used during gameplay."""
from dataclasses import dataclass
from datetime import datetime

@dataclass
class Evidence:
    id: int
    case_id: str
    etype: str
    description: str
    location: str
    collection_time: str
    analysis_result: str = ""
    status: str = "collected"