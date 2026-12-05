"""
Learning Engine Module for KRISH-AI Enhanced
Tracks user feedback and learning statistics using SQLite.
"""

from typing import Dict, List
from modules.database import Database


class LearningEngine:
    """Learning engine that tracks user feedback via SQLite database."""

    def __init__(self, database: Database):
        self.db = database

    def record_feedback(self, user_input: str, ai_response: str,
                        rating: int, category: str = "general") -> int:
        """Record user feedback on AI response."""
        return self.db.save_feedback(user_input, ai_response, rating, category)

    def get_average_rating(self) -> float:
        """Get average user rating from database."""
        stats = self.db.get_stats()
        return stats.get("average_rating", 0.0)

    def get_learning_stats(self) -> Dict:
        """Get learning statistics from database."""
        return self.db.get_stats()

    def add_learned_pattern(self, pattern: str, response: str):
        """Add a learned pattern (stored in database for future use)."""
        # In a production system, this would update a patterns table
        # For now, we log it as a conversation entry
        self.db.save_conversation(pattern, response, "learned", 1.0)