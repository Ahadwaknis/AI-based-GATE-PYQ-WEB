from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import requests, os
from dotenv import load_dotenv
from pathlib import Path
load_dotenv(dotenv_path=Path(__file__).resolve().parent / '.env')

load_dotenv()  # Load the .env file
print("DEBUG: Loaded API key ->", os.getenv("OPENROUTER_API_KEY"))

app = Flask(__name__)
CORS(app)

API_KEY = os.getenv("OPENROUTER_API_KEY")

@app.route('/')
def home():
    return send_from_directory('.', 'index.html')

@app.route('/chat', methods=['POST'])
def chat():
    user_message = request.json.get("message")
    if not API_KEY:
        return jsonify({"error": "API key not found. Please check your .env file."}), 401

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
        "HTTP-Referer": "http://localhost:5000/",
        "X-Title": "Local ChatBot Demo"
    }

    data = {
        "model": "gpt-3.5-turbo",
        "messages": [{"role": "user", "content": user_message}]
    }

    response = requests.post(
        "https://openrouter.ai/api/v1/chat/completions",
        headers=headers,
        json=data
    )

    try:
        response_json = response.json()
    except Exception:
        return jsonify({"error": "Invalid response from OpenRouter."}), 500

    if "choices" in response_json:
        reply = response_json["choices"][0]["message"]["content"]
        return jsonify({"reply": reply})
    else:
        return jsonify({"error": response_json}), 400

if __name__ == "__main__":
    print("Loaded API Key:", "Found" if API_KEY else "Not Found")
    app.run(debug=True)
