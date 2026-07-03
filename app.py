"""
Simple Gemini-powered chatbot
------------------------------
A minimal Flask app that takes a user's message from a web page,
sends it to Google's Gemini API, and returns the reply.
"""

import os
from flask import Flask, request, jsonify, render_template
import google.generativeai as genai
from dotenv import load_dotenv

# Load GEMINI_API_KEY from a local .env file (never commit this file)
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    raise RuntimeError(
        "GEMINI_API_KEY not found. Create a .env file with GEMINI_API_KEY=your_key_here"
    )

genai.configure(api_key=API_KEY)

# You can swap this for another available Gemini model name if needed
MODEL_NAME = "gemini-1.5-flash"
model = genai.GenerativeModel(MODEL_NAME)

app = Flask(__name__)

# Keep a simple in-memory chat session (resets when the server restarts)
chat_session = model.start_chat(history=[])


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    user_message = data.get("message", "").strip()

    if not user_message:
        return jsonify({"error": "Message cannot be empty"}), 400

    try:
        response = chat_session.send_message(user_message)
        return jsonify({"reply": response.text})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    # debug=True is fine for local development only
    app.run(debug=True, port=5000)
