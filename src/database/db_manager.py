"""SQLite database manager for evidence, cases, suspects, etc."""
import sqlite3
import logging
from pathlib import Path
from typing import List, Dict, Any, Optional

logger = logging.getLogger(__name__)

class DatabaseManager:
    def __init__(self, db_path: Path = Path("database/game.db")):
        db_path.parent.mkdir(parents=True, exist_ok=True)
        self.conn = sqlite3.connect(str(db_path), check_same_thread=False)
        self.conn.row_factory = sqlite3.Row
        self._create_tables()

    def _create_tables(self):
        cursor = self.conn.cursor()
        cursor.executescript("""
            CREATE TABLE IF NOT EXISTS evidence (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                case_id TEXT NOT NULL,
                type TEXT NOT NULL,
                description TEXT,
                location TEXT,
                collection_time TEXT,
                analysis_result TEXT,
                status TEXT DEFAULT 'collected'
            );
            CREATE TABLE IF NOT EXISTS suspects (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                case_id TEXT NOT NULL,
                name TEXT,
                age INTEGER,
                occupation TEXT,
                criminal_history TEXT,
                relationship TEXT,
                alibi TEXT,
                motive TEXT,
                stress_level INTEGER,
                truthfulness REAL
            );
            CREATE TABLE IF NOT EXISTS witnesses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                case_id TEXT NOT NULL,
                name TEXT,
                reliability REAL,
                statement TEXT
            );
            CREATE TABLE IF NOT EXISTS statistics (
                key TEXT PRIMARY KEY,
                value TEXT
            );
            CREATE TABLE IF NOT EXISTS achievements (
                id TEXT PRIMARY KEY,
                unlocked INTEGER DEFAULT 0
            );
        """)
        self.conn.commit()

    def add_evidence(self, case_id: str, evidence_type: str, description: str,
                     location: str, collection_time: str) -> int:
        cursor = self.conn.cursor()
        cursor.execute(
            "INSERT INTO evidence (case_id, type, description, location, collection_time) VALUES (?,?,?,?,?)",
            (case_id, evidence_type, description, location, collection_time)
        )
        self.conn.commit()
        return cursor.lastrowid

    def get_evidence_for_case(self, case_id: str) -> List[Dict[str, Any]]:
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM evidence WHERE case_id=?", (case_id,))
        return [dict(row) for row in cursor.fetchall()]

    def add_suspect(self, case_id: str, name: str, age: int, occupation: str,
                    criminal_history: str, relationship: str, alibi: str, motive: str,
                    stress: int, truthfulness: float) -> int:
        cursor = self.conn.cursor()
        cursor.execute(
            "INSERT INTO suspects (case_id,name,age,occupation,criminal_history,relationship,alibi,motive,stress_level,truthfulness) "
            "VALUES (?,?,?,?,?,?,?,?,?,?)",
            (case_id, name, age, occupation, criminal_history, relationship, alibi, motive, stress, truthfulness)
        )
        self.conn.commit()
        return cursor.lastrowid

    def get_suspects_for_case(self, case_id: str) -> List[Dict[str, Any]]:
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM suspects WHERE case_id=?", (case_id,))
        return [dict(row) for row in cursor.fetchall()]

    def add_witness(self, case_id: str, name: str, reliability: float, statement: str):
        cursor = self.conn.cursor()
        cursor.execute("INSERT INTO witnesses (case_id, name, reliability, statement) VALUES (?,?,?,?)",
                       (case_id, name, reliability, statement))
        self.conn.commit()

    def get_witnesses_for_case(self, case_id: str) -> List[Dict[str, Any]]:
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM witnesses WHERE case_id=?", (case_id,))
        return [dict(row) for row in cursor.fetchall()]

    def update_statistic(self, key: str, value: str):
        cursor = self.conn.cursor()
        cursor.execute("INSERT OR REPLACE INTO statistics (key, value) VALUES (?,?)", (key, value))
        self.conn.commit()

    def get_statistic(self, key: str) -> Optional[str]:
        cursor = self.conn.cursor()
        cursor.execute("SELECT value FROM statistics WHERE key=?", (key,))
        row = cursor.fetchone()
        return row["value"] if row else None

    def unlock_achievement(self, ach_id: str):
        cursor = self.conn.cursor()
        cursor.execute("INSERT OR REPLACE INTO achievements (id, unlocked) VALUES (?,1)", (ach_id,))
        self.conn.commit()

    def get_achievements(self) -> List[Dict[str, Any]]:
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM achievements")
        return [dict(row) for row in cursor.fetchall()]

    def close(self):
        self.conn.close()