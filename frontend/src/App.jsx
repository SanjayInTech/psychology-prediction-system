import { useState } from "react";
import axios from "axios";

const SCENARIOS = [
  { id: 1, text: "You have an important deadline approaching and feel overwhelmed by the workload." },
  { id: 2, text: "You're stuck in heavy traffic and running late for a crucial meeting." },
  { id: 3, text: "You just received a last-minute request from your boss to redo a project." },
  { id: 4, text: "You're juggling multiple tasks and can't seem to focus on any of them." },
  { id: 5, text: "Your computer crashes right before you were about to submit an important document." },
  { id: 6, text: "You forgot about a scheduled appointment and missed it entirely." },
  { id: 7, text: "You have too many commitments this week and don't know how to manage your time." },
  { id: 8, text: "You're waiting for important news and can't stop checking your phone." },
  { id: 9, text: "You're in a crowded place and feel like everyone is staring at you." },
  { id: 10, text: "You have to give a presentation in front of a large audience tomorrow." },
  { id: 11, text: "You hear a strange noise in your house late at night." },
  { id: 12, text: "You're about to board a flight but feel uneasy about flying." },
  { id: 13, text: "You receive a mysterious message from an unknown number." },
  { id: 14, text: "You're walking alone in a dimly lit street and hear footsteps behind you." },
  { id: 15, text: "You feel like your friends have been ignoring you lately." },
  { id: 16, text: "You failed an exam despite studying hard for it." },
  { id: 17, text: "You spend the weekend alone at home while everyone else is out having fun." },
  { id: 18, text: "You feel like nothing you do is ever good enough." },
  { id: 19, text: "You wake up and feel like there's no point in getting out of bed." },
  { id: 20, text: "You think about the past and regret many of the decisions you made." },
  { id: 21, text: "You feel disconnected from the people around you, even when they're right there." },
];

const OPTIONS = [
  { value: 0, label: "Calm", desc: "I would handle this easily" },
  { value: 1, label: "Mildly Concerned", desc: "I would feel some worry" },
  { value: 2, label: "Moderately Stressed", desc: "I would be quite anxious" },
  { value: 3, label: "Very Distressed", desc: "I would feel overwhelmed" },
];

const API_URL = "/api/predict";

export default function App() {
  const [answers, setAnswers] = useState(Array(21).fill(null));
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const answeredCount = answers.filter((a) => a !== null).length;

  const handleSelect = (index, value) => {
    const next = [...answers];
    next[index] = value;
    setAnswers(next);
  };

  const handleSubmit = async () => {
    if (answeredCount < 21) return;
    setLoading(true);
    setError("");
    try {
      const { data } = await axios.post(API_URL, { answers });
      setResult(data);
    } catch (err) {
      setError(err.response?.data?.error || "Something went wrong. Please try again.");
    } finally {
      setLoading(false);
    }
  };

  const handleReset = () => {
    setAnswers(Array(21).fill(null));
    setResult(null);
    setError("");
  };

  if (result) {
    return (
      <div className="glass result-card">
        <h1>Your Results</h1>
        <div className="result-prediction">{result.prediction}</div>
        <div className="scores">
          <div className="score-badge">
            <div className="score-label">Stress</div>
            <div className="score-value">{result.stress_score}</div>
          </div>
          <div className="score-badge">
            <div className="score-label">Anxiety</div>
            <div className="score-value">{result.anxiety_score}</div>
          </div>
          <div className="score-badge">
            <div className="score-label">Depression</div>
            <div className="score-value">{result.depression_score}</div>
          </div>
        </div>
        <div className="recommendation">{result.recommendation}</div>
        <button className="reset-btn" onClick={handleReset}>
          Take Assessment Again
        </button>
      </div>
    );
  }

  return (
    <div>
      <h1>Psychology Prediction System</h1>
      <p className="subtitle">
        Respond to 21 real-life scenarios to assess your mental wellbeing
      </p>

      <div className="progress-bar">
        <div
          className="progress-fill"
          style={{ width: `${(answeredCount / 21) * 100}%` }}
        />
      </div>

      {SCENARIOS.map((s, i) => (
        <div className="question-card" key={s.id}>
          <div className="question-text">{s.text}</div>
          <div className="options">
            {OPTIONS.map((opt) => (
              <button
                key={opt.value}
                className={`option-btn${answers[i] === opt.value ? " active" : ""}`}
                onClick={() => handleSelect(i, opt.value)}
              >
                {opt.label}
              </button>
            ))}
          </div>
        </div>
      ))}

      <div className="submit-area">
        <button
          className="submit-btn"
          disabled={answeredCount < 21 || loading}
          onClick={handleSubmit}
        >
          {loading ? "Analyzing..." : "Get Prediction"}
        </button>
      </div>

      {error && <p className="error-msg">{error}</p>}
    </div>
  );
}
