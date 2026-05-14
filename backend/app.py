import os
import time
import logging
from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
import joblib
import numpy as np

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
CORS(app)

limiter = Limiter(
    get_remote_address,
    app=app,
    default_limits=["200 per day", "50 per hour", "10 per minute"],
    storage_uri="memory://",
)

QUESTIONS = {
    "stress": list(range(0, 7)),
    "anxiety": list(range(7, 15)),
    "depression": list(range(15, 21)),
}

CATEGORY_MAP = {
    "stress": "Stress",
    "anxiety": "Anxiety",
    "depression": "Depression",
}

RECOMMENDATIONS = {
    "Normal": "You're doing well! Maintain a healthy lifestyle with regular exercise, balanced diet, and adequate sleep. Continue practicing mindfulness to stay balanced.",
    "Stress": "Practice relaxation techniques like deep breathing, meditation, or yoga. Consider time management strategies and ensure you're taking breaks. Talk to friends or family about what's bothering you.",
    "Anxiety": "Try grounding techniques (5-4-3-2-1 method), limit caffeine, and establish a consistent sleep routine. Consider speaking with a counselor about cognitive behavioral therapy techniques.",
    "Depression": "Reach out to a mental health professional. Maintain social connections even when it feels difficult. Set small daily goals, engage in physical activity, and prioritize sleep hygiene.",
}

model = None
model_path = os.path.join(os.path.dirname(__file__), "..", "model", "model.pkl")
if os.path.exists(model_path):
    try:
        model = joblib.load(model_path)
        logger.info("Model loaded successfully")
    except Exception as e:
        logger.error(f"Failed to load model: {e}")


def compute_scores(answers):
    scores = {}
    for category, indices in QUESTIONS.items():
        scores[category] = sum(answers[i] for i in indices if i < len(answers))
    return scores


def categorize_prediction(scores):
    threshold = 10
    candidates = [(cat, score) for cat, score in scores.items() if score >= threshold]
    if not candidates:
        return "Normal"
    return CATEGORY_MAP.get(max(candidates, key=lambda x: x[1])[0], "Normal")


def get_recommendation(prediction):
    return RECOMMENDATIONS.get(prediction, "Consult a mental health professional.")


@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "model_loaded": model is not None})


@app.route("/api/predict", methods=["POST"])
@limiter.limit("10 per minute")
def predict():
    data = request.get_json()
    if not data or "answers" not in data:
        return jsonify({"error": "Missing 'answers' field"}), 400

    answers = data["answers"]
    if not isinstance(answers, list) or len(answers) != 21:
        return jsonify({"error": "Answers must be a list of 21 integers (0-3)"}), 400

    if not all(isinstance(a, int) and 0 <= a <= 3 for a in answers):
        return jsonify({"error": "Each answer must be an integer between 0 and 3"}), 400

    scores = compute_scores(answers)

    if model is not None:
        try:
            prediction_label = model.predict([answers])[0]
        except Exception as e:
            logger.error(f"Model prediction error: {e}")
            prediction_label = categorize_prediction(scores)
    else:
        prediction_label = categorize_prediction(scores)

    response = {
        "prediction": prediction_label,
        "stress_score": scores["stress"],
        "anxiety_score": scores["anxiety"],
        "depression_score": scores["depression"],
        "max_possible_score": 21,
        "recommendation": get_recommendation(prediction_label),
        "timestamp": int(time.time()),
    }
    return jsonify(response)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    debug = os.environ.get("FLASK_DEBUG", "false").lower() == "true"
    app.run(host="0.0.0.0", port=port, debug=debug)
