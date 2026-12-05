"""
Database Module for KRISH-AI Enhanced
SQLite database for persistent storage of conversations and feedback.
"""

import sqlite3
import os
from datetime import datetime
from typing import List, Dict, Optional
from config import DATABASE_PATH, DB_TABLE_CONVERSATIONS, DB_TABLE_FEEDBACK


class Database:
    """SQLite database manager for KRISH-AI."""

    def __init__(self):
        self.db_path = DATABASE_PATH
        self._ensure_tables()

    def _get_connection(self):
        """Get a database connection."""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def _ensure_tables(self):
        """Ensure database tables exist."""
        from database.init_db import init_database
        init_database()

    def save_conversation(self, user_input: str, ai_response: str,
                          category: str, confidence: float) -> int:
        """Save a conversation exchange to the database."""
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute(
            f"INSERT INTO {DB_TABLE_CONVERSATIONS} "
            f"(timestamp, user_input, ai_response, category, confidence) "
            f"VALUES (?, ?, ?, ?, ?)",
            (datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
             user_input, ai_response, category, confidence)
        )
        conn.commit()
        last_id = cursor.lastrowid
        conn.close()
        return last_id

    def save_feedback(self, user_input: str, ai_response: str,
                      rating: int, category: str) -> int:
        """Save user feedback to the database."""
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute(
            f"INSERT INTO {DB_TABLE_FEEDBACK} "
            f"(timestamp, user_input, ai_response, rating, category) "
            f"VALUES (?, ?, ?, ?, ?)",
            (datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
             user_input, ai_response, rating, category)
        )
        conn.commit()
        last_id = cursor.lastrowid
        conn.close()
        return last_id

    def get_recent_conversations(self, limit: int = 50) -> List[Dict]:
        """Get recent conversations from database."""
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute(
            f"SELECT * FROM {DB_TABLE_CONVERSATIONS} "
            f"ORDER BY id DESC LIMIT ?",
            (limit,)
        )
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]

    def search_conversations(self, keyword: str) -> List[Dict]:
        """Search conversations by keyword."""
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute(
            f"SELECT * FROM {DB_TABLE_CONVERSATIONS} "
            f"WHERE user_input LIKE ? OR ai_response LIKE ? "
            f"ORDER BY id DESC",
            (f"%{keyword}%", f"%{keyword}%")
        )
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]

    def get_stats(self) -> Dict:
        """Get database statistics."""
        conn = self._get_connection()
        cursor = conn.cursor()

        # Total conversations
        cursor.execute(f"SELECT COUNT(*) FROM {DB_TABLE_CONVERSATIONS}")
        total_conversations = cursor.fetchone()[0]

        # Categories count
        cursor.execute(
            f"SELECT category, COUNT(*) as cnt FROM {DB_TABLE_CONVERSATIONS} "
            f"GROUP BY category"
        )
        categories = {row[0]: row[1] for row in cursor.fetchall()}

        # Average confidence
        cursor.execute(f"SELECT AVG(confidence) FROM {DB_TABLE_CONVERSATIONS}")
        avg_confidence = cursor.fetchone()[0] or 0.0

        # Feedback stats
        cursor.execute(f"SELECT COUNT(*), AVG(rating) FROM {DB_TABLE_FEEDBACK}")
        feedback = cursor.fetchone()
        total_feedback = feedback[0] or 0
        avg_rating = feedback[1] or 0.0

        conn.close()

        return {
            "total_conversations": total_conversations,
            "categories": categories,
            "average_confidence": round(avg_confidence, 2),
            "total_feedback": total_feedback,
            "average_rating": round(avg_rating, 2),
        }

    def clear_conversations(self):
        """Clear all conversations from database."""
        conn = self._get_connection()
        cursor = conn.cursor()
        cursor.execute(f"DELETE FROM {DB_TABLE_CONVERSATIONS}")
        conn.commit()
        conn.close()