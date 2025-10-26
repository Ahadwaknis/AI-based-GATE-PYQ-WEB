from flask import Flask, request, jsonify, send_from_directory
import os, json

app = Flask(__name__, static_folder='public')

@app.route("/get-questions", methods=["POST"])
def get_questions():
    data = request.get_json()
    subject = data.get("subject")
    file_path = os.path.join("pyq", f"{subject}.json")
    print("Looking for file:", file_path)   # <-- debug
    if not os.path.exists(file_path):
        return jsonify({"error": f"No questions found for '{subject}'"}), 404
    with open(file_path, "r") as f:
        questions = json.load(f)
    return jsonify({"questions": questions})

@app.route("/", methods=["GET"])
def index():
    return send_from_directory(app.static_folder, "subject.html")

@app.route("/<path:path>", methods=["GET"])
def serve_file(path):
    full_path = os.path.join(app.static_folder, path)
    if os.path.exists(full_path):
        return send_from_directory(app.static_folder, path)
    return "404 Not Found", 404

if __name__ == "__main__":
    print("Server running at http://127.0.0.1:5000")
    app.run(debug=True, port=5000)
