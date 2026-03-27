import sqlite3
import os
from datetime import datetime

class DatabaseManager:

    def __init__(self, db_path="database/violations.db"):
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        self.conn = sqlite3.connect(db_path)
        self.create_table()

    def create_table(self):
        self.conn.execute('''
        CREATE TABLE IF NOT EXISTS violations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            motion_score REAL
        )
        ''')
        self.conn.commit()

    def log_violation(self, motion_score):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.conn.execute(
            "INSERT INTO violations (timestamp, motion_score) VALUES (?, ?)",
            (timestamp, motion_score)
        )
        self.conn.commit()

    def fetch_all(self):
        return self.conn.execute("SELECT * FROM violations").fetchall()

    def fetch_daily_summary(self):
        return self.conn.execute(
            "SELECT date(timestamp), COUNT(*) FROM violations GROUP BY date(timestamp)"
        ).fetchall()