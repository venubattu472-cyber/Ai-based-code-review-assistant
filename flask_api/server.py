from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

AI_REVIEW_URL = "http://ai_service:8000/review"  # Internal URL of the AI service

@app.route('/api/review', methods=['POST'])
def proxy_review():
    data = request.get_json()
    try:
        res = requests.post(AI_REVIEW_URL, json=data)
        return jsonify(res.json())
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
