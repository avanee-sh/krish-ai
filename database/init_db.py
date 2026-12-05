"""
Database Initialization Module
Creates SQLite database with tables for conversations and feedback.
"""

import sys
import os

# Add parent directory to path so we can import config
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import sqlite3
from config import DATABASE_PATH, DB_TABLE_CONVERSATIONS, DB_TABLE_FEEDBACK


def init_database():
    """Initialize SQLite database with required tables."""
    db_dir = os.path.dirname(DATABASE_PATH)
    if db_dir and not os.path.exists(db_dir):
        os.makedirs(db_dir)

    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    # Conversations table
    cursor.execute(f"""
        CREATE TABLE IF NOT EXISTS {DB_TABLE_CONVERSATIONS} (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            user_input TEXT NOT NULL,
            ai_response TEXT NOT NULL,
            category TEXT DEFAULT 'general',
            confidence REAL DEFAULT 0.0
        )
    """)

    # Feedback table
    cursor.execute(f"""
        CREATE TABLE IF NOT EXISTS {DB_TABLE_FEEDBACK} (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            user_input TEXT NOT NULL,
            ai_response TEXT NOT NULL,
            rating INTEGER DEFAULT 0,
            category TEXT DEFAULT 'general'
        )
    """)

    conn.commit()
    conn.close()
    print(f"Database initialized: {DATABASE_PATH}")


def get_connection():
    """Get a database connection."""
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn


if __name__ == "__main__":
    init_database()