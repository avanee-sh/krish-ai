# 🤖 KRISH-AI Enhanced — Intelligent AI Chatbot

**MCA Mini Project — Artificial Intelligence**

A full-stack AI chatbot with **Python + Flask + SQLite + scikit-learn + HTML/CSS/JavaScript**.

## 🚀 Technologies Used

| Technology | Purpose |
|------------|---------|
| **Python 3.15+** | Backend AI logic |
| **Flask** | Web framework & API |
| **SQLite** | Persistent database |
| **scikit-learn** | Intent classification (ML) |
| **HTML5/CSS3** | Frontend interface |
| **JavaScript** | Interactive chat UI |
| **Pillow** | Image handling |

## 🎯 Features

- **AI Intent Classification** using scikit-learn (SVM + TF-IDF)
- **SQLite Database** for persistent conversation storage
- **Web Interface** accessible via browser
- **Real-time chat** with typing indicators
- **User feedback system** (thumbs up/down ratings)
- **Conversation history** with search
- **AI statistics dashboard**
- **Cyberpunk dark theme** UI
- **Responsive design** for mobile & desktop

## 🚀 Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Initialize database
python database/init_db.py

# 3. Run the AI server
python app.py

# 4. Open browser to:
http://localhost:5000
```

## 📁 Project Structure

```
KRISH-AI-ENHANCED/
├── app.py                    # Flask web application
├── config.py                 # Configuration settings
├── requirements.txt          # Python dependencies
├── database/
│   └── init_db.py            # SQLite database initialization
├── modules/
│   ├── __init__.py
│   ├── ai_brain.py           # AI logic with scikit-learn
│   ├── database.py           # SQLite database manager
│   └── learning_engine.py    # Feedback & learning engine
├── web/
│   ├── templates/
│   │   └── index.html        # Frontend HTML
│   └── static/
│       ├── css/style.css     # Cyberpunk CSS
│       └── js/app.js         # Frontend JavaScript
├── docs/
│   ├── project_report.md
│   └── user_guide.md
└── assets/
    └── LOGO_PLACEHOLDER.txt
```

## 📊 AI Capabilities

| Category | Examples |
|----------|----------|
| Greeting | "hi", "hello", "good morning" |
| Farewell | "bye", "goodbye", "see you" |
| Help | "help", "what can you do" |
| About | "who are you", "your name" |
| Technology | "python", "AI", "coding", "software" |
| Cyber Security | "phishing", "firewall", "encryption", "malware" |
| General | "how are you", "what's up" |

## 📄 Documentation

- `docs/project_report.md` — Full project report for MCA submission
- `docs/user_guide.md` — User guide

## ⚠️ Disclaimer

For educational purposes only. Not a replacement for professional AI services.