"""Save and load player progress using JSON."""
import json
import logging
from pathlib import Path
from typing import Any, Dict, Optional

logger = logging.getLogger(__name__)

class SaveManager:
    def __init__(self, save_dir: Path = Path("saves")):
        self.save_dir = save_dir
        self.save_dir.mkdir(parents=True, exist_ok=True)
        self.player_state_file = self.save_dir / "player_state.json"
        self.save_slots_file = self.save_dir / "save_slots.json"

    def save_player_state(self, data: Dict[str, Any]) -> bool:
        try:
            with open(self.player_state_file, "w") as f:
                json.dump(data, f, indent=2)
            return True
        except Exception as e:
            logger.error(f"Failed to save player state: {e}")
            return False

    def load_player_state(self) -> Dict[str, Any]:
        try:
            if self.player_state_file.exists():
                with open(self.player_state_file, "r") as f:
                    return json.load(f)
        except Exception as e:
            logger.error(f"Failed to load player state: {e}")
        return {
            "active_case": None,
            "rank": "Rookie Detective",
            "experience": 0,
            "reputation": 50,
            "stats": {
                "cases_solved": 0,
                "cases_failed": 0,
                "arrests": 0,
                "evidence_collected": 0,
                "interrogations": 0,
                "accuracy_rate": 0.0,
                "conviction_rate": 0.0,
                "play_time": 0.0
            }
        }

    def save_game_slot(self, slot_id: int, case_data: Dict[str, Any]) -> bool:
        try:
            slots = self._load_slots()
            slots[str(slot_id)] = case_data
            with open(self.save_slots_file, "w") as f:
                json.dump(slots, f, indent=2)
            return True
        except Exception as e:
            logger.error(f"Save slot {slot_id} failed: {e}")
            return False

    def load_game_slot(self, slot_id: int) -> Optional[Dict[str, Any]]:
        slots = self._load_slots()
        return slots.get(str(slot_id))

    def _load_slots(self) -> Dict[str, Any]:
        try:
            if self.save_slots_file.exists():
                with open(self.save_slots_file, "r") as f:
                    return json.load(f)
        except Exception:
            pass
        return {}