from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import ollama
import json
import os
import re

# Initialize Flask app
app = Flask(__name__, static_folder='public')
CORS(app)

# ------------------------------
# Serve HTML pages
# ------------------------------

@app.route("/", defaults={'path': 'index.html'})
@app.route("/<path:path>")
def serve_file(path):
    """Serves static files from the 'public' folder."""
    full_path = os.path.join(app.static_folder, path)
    if os.path.exists(full_path):
        return send_from_directory(app.static_folder, path)
    return "404: File not found", 404

# ------------------------------
# Ollama MCQ generation
# ------------------------------

@app.route("/generate-mcqs", methods=["POST"])
def generate_mcqs():
    data = request.get_json()
    topic = data.get("topic", "")
    if not topic:
        return jsonify({"error": "No topic provided"}), 400

    prompt = f"""
Generate 10 previous-year GATE CSE questions for the topic: '{topic}'.
Each question must have:
- year
- question text
- 4 options labeled A, B, C, D, with actual answer text (not just letters)
- correct answer (provide the actual answer text, not just the letter)

Return strictly valid JSON wrapped in triple backticks like this:

```json
[
  {{
    "year":"2024",
    "question":"What is the time complexity of binary search?",
    "options":["O(n)","O(log n)","O(n^2)","O(1)"],
    "answer":"O(log n)"
  }},
  {{
    "year":"2023",
    "question":"Which data structure uses FIFO principle?",
    "options":["Stack","Queue","Tree","Graph"],
    "answer":"Queue"
  }}
]
```"""

    try:
        response = ollama.chat(
            model="llama3:latest",
            messages=[{"role": "user", "content": prompt}]
        )

        # Extract raw content safely
        content = response.get("message", {}).get("content", "")

        # Try to extract JSON between triple backticks
        match = re.search(r'```json(.*?)```', content, re.DOTALL)
        if match:
            mcqs = json.loads(match.group(1).strip())
        else:
            # Fallback: try parsing the entire response
            mcqs = json.loads(content.strip())

        # Now the "answer" is already the text, so no mapping needed
        return jsonify({"questions": mcqs})

    except Exception as e:
        raw_output = content
        return jsonify({
            "error": "Failed to parse AI response",
            "raw_output": raw_output,
            "exception": str(e)
        }), 500


# ------------------------------
# Run server
# ------------------------------

if __name__ == "__main__":
    print("Server running at http://127.0.0.1:5000")
    app.run(port=5000, debug=True)
