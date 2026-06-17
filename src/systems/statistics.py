"""Tracks and updates player statistics."""
from src.database.db_manager import DatabaseManager

class Statistics:
    def __init__(self, db: DatabaseManager):
        self.db = db

    def increment(self, key: str, amount: int = 1):
        current = self.db.get_statistic(key)
        value = int(current) + amount if current else amount
        self.db.update_statistic(key, str(value))

    def set_float(self, key: str, value: float):
        self.db.update_statistic(key, str(value))

    def get_int(self, key: str) -> int:
        val = self.db.get_statistic(key)
        return int(val) if val else 0

    def get_float(self, key: str) -> float:
        val = self.db.get_statistic(key)
        return float(val) if val else 0.0