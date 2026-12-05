"""
AI Brain Module for KRISH-AI Enhanced
Uses scikit-learn for intent classification and rule-based responses.
"""

import re
import random
import json
import os
from datetime import datetime
from typing import Dict, List, Optional, Tuple

try:
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.svm import SVC
    from sklearn.pipeline import Pipeline
    SKLEARN_AVAILABLE = True
except ImportError:
    SKLEARN_AVAILABLE = False

from config import (
    AI_NAME, RESPONSE_CATEGORIES, COLORS,
)


class AIBrain:
    """AI Brain with scikit-learn intent classification."""

    def __init__(self):
        self.name = AI_NAME
        self.conversation_history = []
        self.intent_classifier = None
        self.vectorizer = None
        self._load_training_data()
        self._train_classifier()

    def _load_training_data(self):
        """Load training patterns for intent classification."""
        self.training_data = {
            "greeting": [
                "hi", "hello", "hey", "good morning", "good afternoon",
                "good evening", "greetings", "yo", "sup", "hiya",
                "good day", "hello there", "hi there"
            ],
            "farewell": [
                "bye", "goodbye", "see you", "farewell", "exit",
                "quit", "good night", "take care", "see you later"
            ],
            "help": [
                "help", "assist", "support", "what can you do",
                "capabilities", "features", "how to use", "guide"
            ],
            "about": [
                "who are you", "what are you", "your name",
                "about you", "krish-ai", "tell me about yourself"
            ],
            "technology": [
                "technology", "tech", "computer", "programming",
                "code", "software", "ai", "artificial intelligence",
                "machine learning", "python", "coding", "developer"
            ],
            "cyber_security": [
                "cyber security", "hack", "phishing", "malware",
                "virus", "security", "firewall", "encryption",
                "password", "secure", "protection", "antivirus"
            ],
            "general": [
                "how are you", "what's up", "how's it going",
                "nice to meet you", "good to see you"
            ],
        }

    def _train_classifier(self):
        """Train scikit-learn intent classifier."""
        if not SKLEARN_AVAILABLE:
            print("scikit-learn not available. Using rule-based matching only.")
            return

        # Prepare training data
        X = []
        y = []
        for category, phrases in self.training_data.items():
            for phrase in phrases:
                X.append(phrase)
                y.append(category)

        # Create pipeline with TF-IDF + SVM
        self.intent_classifier = Pipeline([
            ('tfidf', TfidfVectorizer()),
            ('clf', SVC(kernel='linear', probability=True)),
        ])
        self.intent_classifier.fit(X, y)
        print("AI intent classifier trained successfully!")

    def classify_intent(self, user_input: str) -> Tuple[str, float]:
        """Classify user input into intent category using scikit-learn."""
        if not SKLEARN_AVAILABLE or not self.intent_classifier:
            return self._rule_based_classify(user_input)

        try:
            prediction = self.intent_classifier.predict([user_input])[0]
            probabilities = self.intent_classifier.predict_proba([user_input])[0]
            confidence = max(probabilities)
            return prediction, round(confidence, 2)
        except Exception:
            return self._rule_based_classify(user_input)

    def _rule_based_classify(self, user_input: str) -> Tuple[str, float]:
        """Fallback rule-based classification."""
        user_input_lower = user_input.lower()

        for category, phrases in self.training_data.items():
            for phrase in phrases:
                if phrase in user_input_lower:
                    return category, 0.6

        return "unknown", 0.3

    def generate_response(self, user_input: str) -> Dict:
        """
        Generate AI response using intent classification.
        Returns dictionary with response, category, confidence.
        """
        category, confidence = self.classify_intent(user_input)

        # Get response based on category
        response = self._get_response_for_category(category, user_input)

        # Store in history
        self.conversation_history.append({
            "user": user_input,
            "ai": response,
            "category": category,
            "confidence": confidence,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        })

        return {
            "response": response,
            "category": category,
            "confidence": confidence,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        }

    def _get_response_for_category(self, category: str, user_input: str) -> str:
        """Get appropriate response for the classified category."""
        responses = {
            "greeting": [
                "Hello! I'm KRISH-AI, your intelligent assistant. How can I help you today?",
                "Hi there! Welcome to KRISH-AI. What would you like to discuss?",
                "Greetings! I'm KRISH-AI. Ready to assist you with any questions.",
                "Hello! KRISH-AI at your service. What's on your mind?",
            ],
            "farewell": [
                "Goodbye! Have a great day!",
                "See you later! KRISH-AI signing off.",
                "Farewell! Come back anytime you need help.",
                "Bye! Take care!",
            ],
            "help": [
                "I'm KRISH-AI! I can chat with you, answer questions, and help with various topics. Just type your question!",
                "I can assist you with general conversation, answer questions, and provide information. What do you need help with?",
                "KRISH-AI is here to help! Ask me anything from technology to daily life topics.",
            ],
            "about": [
                "I'm KRISH-AI, an intelligent AI assistant developed for MCA Cyber Security projects.",
                "I'm KRISH-AI! Your personal AI assistant built with Python, Flask, and scikit-learn.",
                "I'm KRISH-AI, designed to help you with questions and conversations.",
            ],
            "technology": [
                "Technology is fascinating! From AI to cybersecurity, there's so much to explore. What specific tech topic interests you?",
                "I love discussing technology! Python, AI, machine learning, cybersecurity - what would you like to know?",
                "Tech is my favorite topic! Whether it's coding, AI, or cybersecurity, I'm here to help.",
            ],
            "cyber_security": [
                "Cybersecurity is crucial! From phishing detection to firewall configuration, I can discuss various security topics.",
                "Great topic! Cybersecurity includes network security, application security, and data protection. What aspect interests you?",
                "Security matters! Whether it's preventing phishing attacks or securing networks, I'm here to discuss it all.",
            ],
            "general": [
                "I'm functioning well, thank you for asking! How about you?",
                "All systems operational! Ready to assist you.",
                "I'm doing great! Thanks for asking. How can I help you today?",
            ],
            "unknown": [
                "I'm not sure I understand that. Could you rephrase your question?",
                "That's interesting! Could you tell me more about that?",
                "I'm still learning. Could you ask that in a different way?",
                "Hmm, I don't have a specific answer for that. What else would you like to discuss?",
            ],
        }

        return random.choice(responses.get(category, responses["unknown"]))

    def get_conversation_history(self) -> List[Dict]:
        """Get the conversation history."""
        return self.conversation_history

    def clear_history(self):
        """Clear conversation history."""
        self.conversation_history = []