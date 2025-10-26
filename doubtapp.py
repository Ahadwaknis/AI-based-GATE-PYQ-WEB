from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import ollama
import os

app = Flask(__name__, static_folder='public')
CORS(app)

@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json()
    question = data.get("question", "")
    if not question:
        return jsonify({"error": "No question provided"}), 400

    # Structured prompt for clear, bullet-style answers
    prompt = f"""
    Answer the following question concisely and clearly.
    Format:
    - Each point  wait should be on a separate line.
    - Use short, readable sentences.
    - Add emojis if suitable to make it visually appealing.
    - Highlight important terms with **bold**.
    Question: {question}
    """

    try:
        response = ollama.chat(
            model="llama3:latest",
            messages=[{"role": "user", "content": prompt}]
        )
        answer = response["message"]["content"]

        # Return structured JSON for frontend styling
        return jsonify({"answer": answer})

    except Exception as e:
        return jsonify({"error": str(e)}), 500

# Serve frontend files
@app.route("/", defaults={'path': 'doubtsolver.html'})
@app.route("/<path:path>")
def serve_file(path):
    return send_from_directory(app.static_folder, path)

if __name__ == "__main__":
    app.run(port=5000)
