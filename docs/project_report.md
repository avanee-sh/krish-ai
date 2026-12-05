# Project Report: KRISH-AI Enhanced — Intelligent AI Chatbot

## 1. Introduction

### 1.1 Project Title
KRISH-AI Enhanced — Intelligent AI Chatbot with SQLite & Machine Learning

### 1.2 Domain
Artificial Intelligence / Natural Language Processing

### 1.3 Academic Level
MCA (Master of Computer Applications) — Mini Project

### 1.4 Problem Statement
Traditional rule-based chatbots lack intelligence and context awareness. KRISH-AI Enhanced combines scikit-learn machine learning with SQLite persistence to create a smart, learning-capable chatbot accessible via web browser.

## 2. Objectives

1. Build a full-stack AI chatbot using Python + Flask
2. Implement intent classification using scikit-learn (SVM)
3. Use SQLite for persistent conversation storage
4. Create a modern web interface with HTML/CSS/JavaScript
5. Add user feedback system for AI improvement
6. Provide statistics dashboard

## 3. Technologies Used

| Layer | Technology |
|-------|------------|
| Frontend | HTML5, CSS3, JavaScript |
| Backend | Python, Flask |
| AI/ML | scikit-learn (SVM, TF-IDF) |
| Database | SQLite |
| Platform | Windows/Linux/macOS |

## 4. System Architecture

```
KRISH-AI Enhanced Architecture
├── Frontend (HTML/CSS/JS)
│   ├── Chat interface
│   ├── Rating system
│   └── Statistics dashboard
├── Backend (Flask)
│   ├── REST API endpoints
│   ├── Session management
│   └── Request handling
├── AI Layer (scikit-learn)
│   ├── Intent classification
│   ├── TF-IDF vectorization
│   └── SVM classifier
└── Database (SQLite)
    ├── Conversations table
    └── Feedback table
```

## 5. AI Classification Algorithm

The AI uses **scikit-learn Pipeline** with:
- **TF-IDF Vectorizer** — Converts text to numerical features
- **Linear SVM Classifier** — Classifies user input into intent categories

Training categories: greeting, farewell, help, about, technology, cyber_security, general, unknown

## 6. Database Schema

### Conversations Table
| Column | Type | Description |
|--------|------|-------------|
| id | INTEGER | Primary key |
| timestamp | TEXT | Message timestamp |
| user_input | TEXT | User's message |
| ai_response | TEXT | AI's response |
| category | TEXT | Intent category |
| confidence | REAL | Classification confidence |

### Feedback Table
| Column | Type | Description |
|--------|------|-------------|
| id | INTEGER | Primary key |
| timestamp | TEXT | Feedback timestamp |
| user_input | TEXT | Original user message |
| ai_response | TEXT | AI's response |
| rating | INTEGER | User rating (1-5) |
| category | TEXT | Intent category |

## 7. Testing

### 7.1 Test Cases

| Test ID | Input | Expected Category |
|---------|-------|-------------------|
| TC01 | "hello" | greeting |
| TC02 | "bye" | farewell |
| TC03 | "help me" | help |
| TC04 | "who are you" | about |
| TC05 | "python programming" | technology |
| TC06 | "phishing attack" | cyber_security |
| TC07 | "random nonsense" | unknown |

### 7.2 Testing Commands
```bash
# Start server
python app.py

# Test API
curl -X POST http://localhost:5000/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "hello"}'
```

## 8. Conclusion

KRISH-AI Enhanced demonstrates a complete full-stack AI chatbot with machine learning intent classification, persistent SQLite storage, and a modern web interface. The modular design allows for easy extension with additional AI features.

## 9. References

1. scikit-learn documentation — https://scikit-learn.org
2. Flask documentation — https://flask.palletsprojects.com
3. SQLite documentation — https://sqlite.org