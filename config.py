# KRISH-AI Enhanced Configuration
APP_NAME = "KRISH-AI Enhanced"
APP_VERSION = "2.0.0"
APP_DESCRIPTION = "Intelligent AI Chatbot with SQLite Database & Web Interface"

# Database Settings
DATABASE_PATH = "database/krish_ai.db"
DB_TABLE_CONVERSATIONS = "conversations"
DB_TABLE_FEEDBACK = "feedback"

# AI Settings
AI_NAME = "KRISH-AI"
MAX_RESPONSE_LENGTH = 500
LEARNING_ENABLED = True

# Colors (Dark Cyberpunk Theme)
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

# Response Categories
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