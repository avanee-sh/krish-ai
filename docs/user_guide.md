# User Guide: KRISH-AI Enhanced

## Installation

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Step 1: Install Dependencies
```cmd
pip install -r requirements.txt
```

### Step 2: Initialize Database
```cmd
python database/init_db.py
```

### Step 3: Run the Application
```cmd
python app.py
```

### Step 4: Open Browser
Navigate to: **http://localhost:5000**

## How to Use

### Chatting with KRISH-AI
1. Type your message in the input box at the bottom
2. Press **Enter** or click **SEND**
3. KRISH-AI will respond with an intelligent answer
4. Rate the response using 👍 or 👎 buttons

### Viewing Statistics
Click on the **📊 AI Statistics** panel at the bottom to see:
- Total conversations
- Average user rating
- Average confidence score

### Searching Conversations
Use the search feature to find past conversations by keyword.

### Clearing History
Click **Clear** in the sidebar to remove all conversation history.

## AI Categories

KRISH-AI can understand and respond to:
- Greetings (hi, hello, good morning)
- Farewells (bye, goodbye, see you)
- Help requests (help, support, what can you do)
- About questions (who are you, your name)
- Technology topics (python, AI, coding, software)
- Cybersecurity (phishing, firewall, encryption, malware)
- General conversation

## Troubleshooting

| Problem | Solution |
|---------|----------|
| `ModuleNotFoundError` | Run `pip install -r requirements.txt` |
| `Port already in use` | Change port in `app.py` or close other app |
| Database errors | Delete `database/krish_ai.db` and re-run `init_db.py` |
| Page not loading | Ensure Flask server is running on port 5000 |

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/chat` | POST | Send message to AI |
| `/api/feedback` | POST | Submit user rating |
| `/api/history` | GET | Get conversation history |
| `/api/stats` | GET | Get AI statistics |
| `/api/search` | GET | Search conversations |
| `/api/clear` | POST | Clear all conversations |