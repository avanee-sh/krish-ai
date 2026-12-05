# KRISH-AI Enhanced Configuration
APP_NAME = "KRISH-AI Enhanced"
APP_VERSION = "2.0.0"
APP_DESCRIPTION = "Intelligent AI Chatbot with Real AI (Gemini/OpenAI) + SQLite"

# ── AI Provider Settings ──
# Options: "gemini", "openai", "rule-based"
AI_PROVIDER = "gemini"

# Google Gemini API Key (Get free key from: https://makersuite.google.com/app/apikey)
GEMINI_API_KEY = "AQ.Ab8RN6K5gjT2U3TdAHWswMMwuzEu-dVITQgooq02Ja7sCIrK23A"  # ← PASTE YOUR KEY HERE

# OpenAI API Key (Paid)
OPENAI_API_KEY = "AQ.Ab8RN6K5gjT2U3TdAHWswMMwuzEu-dVITQgooq02Ja7sCIrK23A"  # ← PASTE YOUR KEY HERE

# Gemini Model
GEMINI_MODEL = "gemini-1.5-flash"

# OpenAI Model
OPENAI_MODEL = "gpt-3.5-turbo"

# ── Database Settings ──
DATABASE_PATH = "database/krish_ai.db"
DB_TABLE_CONVERSATIONS = "conversations"
DB_TABLE_FEEDBACK = "feedback"

# ── AI Settings ──
AI_NAME = "KRISH-AI"
MAX_RESPONSE_LENGTH = 1000
LEARNING_ENABLED = True
FALLBACK_TO_RULE_BASED = True  # Use rule-based if AI API fails

# ── Colors ──
COLORS = {
    "bg_dark": "#0a0a0a",
    "bg_panel": "#141414",
    "accent_blue": "#00d2ff",
    "accent_dark_blue": "#0066cc",
    "accent_magenta": "#ff00ff",
    "text_white": "#ffffff",
    "text_gray": "#aaaaaa",
    "user_msg": "#00d2ff",
    "ai_msg": "#ff00ff",
    "border_color": "#333333",
    "success": "#00ff88",
    "warning": "#ffcc00",
    "danger": "#ff3b30",
}

# ── Response Categories ──
RESPONSE_CATEGORIES = [
    "greeting",
    "farewell",
    "help",
    "about",
    "technology",
    "cyber_security",
    "general",
    "unknown",
]