"""Achievement system tied to DB."""
from src.database.db_manager import DatabaseManager
import logging

logger = logging.getLogger(__name__)

ACHIEVEMENTS = {
    "first_case": "First Case Solved",
    "perfect_investigation": "Perfect Investigation",
    "evidence_100": "100 Evidence Collected",
    "master_detective": "Master Detective",
    "elite_investigator": "Elite Investigator"
}

class AchievementManager:
    def __init__(self, db: DatabaseManager):
        self.db = db

    def unlock(self, ach_id: str) -> bool:
        if ach_id in ACHIEVEMENTS:
            self.db.unlock_achievement(ach_id)
            logger.info(f"Achievement unlocked: {ACHIEVEMENTS[ach_id]}")
            return True
        return False

    def is_unlocked(self, ach_id: str) -> bool:
        achievements = self.db.get_achievements()
        for a in achievements:
            if a["id"] == ach_id and a["unlocked"]:
                return True
        return False

    def get_unlocked_names(self):
        return [ACHIEVEMENTS[a["id"]] for a in self.db.get_achievements() if a["unlocked"]]