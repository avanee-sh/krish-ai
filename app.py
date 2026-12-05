"""
Flask Web Application for KRISH-AI Enhanced
Web-based AI chat interface with SQLite database backend.
"""

import os
import sys
from flask import Flask, render_template, request, jsonify, send_from_directory

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config import APP_NAME, APP_VERSION, APP_DESCRIPTION, COLORS
from modules.ai_brain import AIBrain
from modules.database import Database
from modules.learning_engine import LearningEngine

app = Flask(__name__, template_folder="web/templates", static_folder="web/static")

# Initialize AI components
brain = AIBrain()
database = Database()
learning = LearningEngine(database)


@app.route("/")
def index():
    """Serve the main chat interface."""
    return render_template("index.html",
                           app_name=APP_NAME,
                           app_version=APP_VERSION,
                           app_description=APP_DESCRIPTION,
                           colors=COLORS)


@app.route("/api/chat", methods=["POST"])
def chat():
    """API endpoint for chat messages."""
    data = request.get_json()
    user_input = data.get("message", "").strip()

    if not user_input:
        return jsonify({"error": "No message provided"}), 400

    # Get AI response
    result = brain.generate_response(user_input)

    # Save to database
    database.save_conversation(
        user_input, result["response"],
        result["category"], result["confidence"]
    )

    return jsonify(result)


@app.route("/api/feedback", methods=["POST"])
def feedback():
    """API endpoint for user feedback on AI responses."""
    data = request.get_json()
    user_input = data.get("user_input", "")
    ai_response = data.get("ai_response", "")
    rating = data.get("rating", 0)
    category = data.get("category", "general")

    feedback_id = learning.record_feedback(
        user_input, ai_response, rating, category
    )

    return jsonify({"status": "saved", "id": feedback_id})


@app.route("/api/history", methods=["GET"])
def history():
    """Get conversation history from database."""
    limit = request.args.get("limit", 50, type=int)
    conversations = database.get_recent_conversations(limit)
    return jsonify({"conversations": conversations})


@app.route("/api/stats", methods=["GET"])
def stats():
    """Get AI statistics from database."""
    return jsonify(database.get_stats())


@app.route("/api/search", methods=["GET"])
def search():
    """Search conversations by keyword."""
    keyword = request.args.get("q", "")
    if not keyword:
        return jsonify({"results": []})
    results = database.search_conversations(keyword)
    return jsonify({"results": results})


@app.route("/api/clear", methods=["POST"])
def clear():
    """Clear all conversations."""
    database.clear_conversations()
    brain.clear_history()
    return jsonify({"status": "cleared"})


@app.route("/assets/<path:filename>")
def assets(filename):
    """Serve static assets."""
    return send_from_directory("assets", filename)


if __name__ == "__main__":
    from database.init_db import init_database
    init_database()
    print(f"🚀 {APP_NAME} v{APP_VERSION} starting...")
    print(f"📊 Database: {os.path.abspath('database/krish_ai.db')}")
    print(f"🌐 Web interface: http://localhost:5000")
    app.run(debug=True, host="0.0.0.0", port=5000)