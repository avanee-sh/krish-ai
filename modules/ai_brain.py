"""
AI Brain Module for KRISH-AI Enhanced
Uses REAL AI (Google Gemini / OpenAI) with rule-based fallback.
"""

import json
import random
import re
from datetime import datetime
from typing import Dict, List, Optional, Tuple

import requests

from config import (
    AI_NAME, AI_PROVIDER, GEMINI_API_KEY, OPENAI_API_KEY,
    GEMINI_MODEL, OPENAI_MODEL, FALLBACK_TO_RULE_BASED,
    RESPONSE_CATEGORIES, COLORS
)


class AIBrain:
    """AI Brain with REAL AI integration (Gemini/OpenAI) + rule-based fallback."""

    def __init__(self):
        self.name = AI_NAME
        self.conversation_history = []
        self.provider = AI_PROVIDER
        self._load_rule_based_patterns()

    def _load_rule_based_patterns(self):
        """Load rule-based patterns as fallback."""
        self.training_data = {
            "greeting": ["hi", "hello", "hey", "good morning", "good afternoon", "good evening", "greetings"],
            "farewell": ["bye", "goodbye", "see you", "farewell", "exit", "quit", "good night"],
            "help": ["help", "assist", "support", "what can you do", "capabilities"],
            "about": ["who are you", "what are you", "your name", "about you", "krish-ai"],
            "technology": ["technology", "tech", "computer", "programming", "code", "software", "ai", "artificial intelligence"],
            "cyber_security": ["cyber security", "hack", "phishing", "malware", "virus", "security", "firewall", "encryption"],
            "general": ["how are you", "what's up", "how's it going", "nice to meet you"],
        }

        self.rule_responses = {
            "greeting": [
                "Hello! I'm KRISH-AI, your intelligent assistant. How can I help you today?",
                "Hi there! Welcome to KRISH-AI. What would you like to discuss?",
                "Greetings! I'm KRISH-AI. Ready to assist you with any questions.",
            ],
            "farewell": [
                "Goodbye! Have a great day!",
                "See you later! KRISH-AI signing off.",
                "Farewell! Come back anytime you need help.",
            ],
            "help": [
                "I'm KRISH-AI! I can chat with you, answer questions, and help with various topics.",
                "I can assist you with general conversation and answer questions.",
                "KRISH-AI is here to help! Ask me anything.",
            ],
            "about": [
                "I'm KRISH-AI, an intelligent AI assistant with real AI capabilities.",
                "I'm KRISH-AI! Your personal AI assistant built with Python and real AI models.",
            ],
            "technology": [
                "Technology is fascinating! From AI to cybersecurity, there's so much to explore.",
                "I love discussing technology! Python, AI, machine learning - what interests you?",
            ],
            "cyber_security": [
                "Cybersecurity is crucial! From phishing detection to firewall configuration.",
                "Security matters! Whether it's preventing attacks or securing networks.",
            ],
            "general": [
                "I'm functioning well, thank you for asking! How about you?",
                "All systems operational! Ready to assist you.",
            ],
            "unknown": [
                "I'm not sure I understand that. Could you rephrase your question?",
                "That's interesting! Could you tell me more?",
                "I'm still learning. Could you ask that differently?",
            ],
        }

    # ── REAL AI: Google Gemini ──
    def _call_gemini(self, user_input: str) -> Optional[str]:
        """Call Google Gemini API for real AI response."""
        if not GEMINI_API_KEY or GEMINI_API_KEY == "":
            return None

        try:
            url = f"https://generativelanguage.googleapis.com/v1beta/models/{GEMINI_MODEL}:generateContent?key={GEMINI_API_KEY}"

            # Build conversation context
            contents = []
            for msg in self.conversation_history[-10:]:  # Last 10 messages for context
                if msg.get("user"):
                    contents.append({
                        "role": "user",
                        "parts": [{"text": msg["user"]}]
                    })
                if msg.get("ai"):
                    contents.append({
                        "role": "model",
                        "parts": [{"text": msg["ai"]}]
                    })

            contents.append({
                "role": "user",
                "parts": [{"text": user_input}]
            })

            payload = {
                "contents": contents,
                "generationConfig": {
                    "temperature": 0.7,
                    "topK": 40,
                    "topP": 0.95,
                    "maxOutputTokens": 1024,
                }
            }

            response = requests.post(url, json=payload, timeout=30)

            if response.status_code == 200:
                data = response.json()
                if "candidates" in data and len(data["candidates"]) > 0:
                    candidate = data["candidates"][0]
                    if "content" in candidate and "parts" in candidate["content"]:
                        return candidate["content"]["parts"][0]["text"]
            elif response.status_code == 403:
                print("Gemini API: Invalid API key or quota exceeded")
            elif response.status_code == 429:
                print("Gemini API: Rate limit exceeded")

            return None

        except Exception as e:
            print(f"Gemini API error: {e}")
            return None

    # ── REAL AI: OpenAI ──
    def _call_openai(self, user_input: str) -> Optional[str]:
        """Call OpenAI API for real AI response."""
        if not OPENAI_API_KEY or OPENAI_API_KEY == "":
            return None

        try:
            url = "https://api.openai.com/v1/chat/completions"

            headers = {
                "Authorization": f"Bearer {OPENAI_API_KEY}",
                "Content-Type": "application/json",
            }

            messages = [{"role": "system", "content": f"You are {AI_NAME}, a helpful and intelligent AI assistant."}]

            # Add conversation context
            for msg in self.conversation_history[-10:]:
                if msg.get("user"):
                    messages.append({"role": "user", "content": msg["user"]})
                if msg.get("ai"):
                    messages.append({"role": "assistant", "content": msg["ai"]})

            messages.append({"role": "user", "content": user_input})

            payload = {
                "model": OPENAI_MODEL,
                "messages": messages,
                "temperature": 0.7,
                "max_tokens": 1024,
            }

            response = requests.post(url, headers=headers, json=payload, timeout=30)

            if response.status_code == 200:
                data = response.json()
                if "choices" in data and len(data["choices"]) > 0:
                    return data["choices"][0]["message"]["content"]
            elif response.status_code == 401:
                print("OpenAI API: Invalid API key")
            elif response.status_code == 429:
                print("OpenAI API: Rate limit exceeded")

            return None

        except Exception as e:
            print(f"OpenAI API error: {e}")
            return None

    # ── Rule-based fallback ──
    def _rule_based_response(self, user_input: str) -> Tuple[str, str, float]:
        """Fallback rule-based response."""
        user_input_lower = user_input.lower()

        # Match category
        best_category = "unknown"
        for category, phrases in self.training_data.items():
            for phrase in phrases:
                if phrase in user_input_lower:
                    best_category = category
                    break
            if best_category != "unknown":
                break

        # Get response
        responses = self.rule_responses.get(best_category, self.rule_responses["unknown"])
        response = random.choice(responses)

        return response, best_category, 0.6

    # ── Main generate method ──
    def generate_response(self, user_input: str) -> Dict:
        """
        Generate AI response using REAL AI (Gemini/OpenAI) with rule-based fallback.
        """
        ai_response = None
        category = "unknown"
        confidence = 0.0
        provider_used = "rule-based"

        # Try real AI first
        if self.provider == "gemini":
            ai_response = self._call_gemini(user_input)
            provider_used = "gemini"
        elif self.provider == "openai":
            ai_response = self._call_openai(user_input)
            provider_used = "openai"

        # Fallback to rule-based if AI failed or not configured
        if ai_response is None and FALLBACK_TO_RULE_BASED:
            ai_response, category, confidence = self._rule_based_response(user_input)
            provider_used = "rule-based"
        elif ai_response is not None:
            # Determine category from AI response (simple keyword check)
            category = self._categorize_response(user_input, ai_response)
            confidence = 0.9  # High confidence for real AI

        # If still None, use emergency fallback
        if ai_response is None:
            ai_response = "I'm sorry, I'm having trouble connecting to my AI brain. Please check your API key configuration."
            category = "error"
            confidence = 0.0
            provider_used = "error"

        # Store in history
        self.conversation_history.append({
            "user": user_input,
            "ai": ai_response,
            "category": category,
            "confidence": confidence,
            "provider": provider_used,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        })

        return {
            "response": ai_response,
            "category": category,
            "confidence": confidence,
            "provider": provider_used,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        }

    def _categorize_response(self, user_input: str, ai_response: str) -> str:
        """Simple categorization for AI responses."""
        combined = (user_input + " " + ai_response).lower()
        for category, phrases in self.training_data.items():
            for phrase in phrases:
                if phrase in combined:
                    return category
        return "general"

    def get_conversation_history(self) -> List[Dict]:
        """Get the conversation history."""
        return self.conversation_history

    def clear_history(self):
        """Clear conversation history."""
        self.conversation_history = []

    def get_provider_info(self) -> Dict:
        """Get current AI provider info."""
        return {
            "provider": self.provider,
            "gemini_configured": bool(GEMINI_API_KEY and GEMINI_API_KEY != ""),
            "openai_configured": bool(OPENAI_API_KEY and OPENAI_API_KEY != ""),
            "fallback_enabled": FALLBACK_TO_RULE_BASED,
        }