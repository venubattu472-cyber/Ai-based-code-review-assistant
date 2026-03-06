import logging
from flask import Flask, send_from_directory, jsonify, request
from flask_cors import CORS
import os
import requests

logging.basicConfig(level=logging.INFO)
app = Flask(__name__, static_folder="../frontend", static_url_path="")
CORS(app)

AI_SERVICE_URL = os.getenv("AI_SERVICE_URL", "http://fastapi_backend:8000")

@app.route("/")
def serve_index():
    return send_from_directory("../frontend", "index.html")

@app.route("/analyze")
def serve_analyze():
    return send_from_directory("../frontend", "static_analyze.html")

@app.route("/<path:path>")
def serve_static(path):
    return send_from_directory("../frontend", path)

@app.route("/api/review", methods=["POST"])
def review_code():
    try:
        data = request.get_json()
        logging.info(f"Forwarding review request to FastAPI: {data}")
        r = requests.post(f"{AI_SERVICE_URL}/api/review", json=data, timeout=30)
        r.raise_for_status()
        return jsonify(r.json())
    except requests.exceptions.RequestException as e:
        logging.error(f"FastAPI call failed: {e}")
        return jsonify({"error": "AI service unavailable"}), 503

@app.route("/api/static_analyze", methods=["POST"])
def static_analyze():
    try:
        data = request.get_json()
        logging.info(f"Forwarding static analysis request to FastAPI: {data}")
        r = requests.post(f"{AI_SERVICE_URL}/api/static_analyze", json=data, timeout=60)
        r.raise_for_status()
        return jsonify(r.json())
    except requests.exceptions.RequestException as e:
        logging.error(f"Static analysis call failed: {e}")
        return jsonify({"error": "Static analysis service unavailable"}), 503

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
