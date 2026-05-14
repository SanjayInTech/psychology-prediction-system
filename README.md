# Psychology Prediction System
## Mental Health Assessment Through Interactive Storytelling

An interactive mental health assessment system that predicts psychological conditions (Normal, Stress, Anxiety, Depression) through a story-based questionnaire. Users respond to 21 real-life scenarios, and a machine learning model provides instant predictions with personalized recommendations.

### Tech Stack
- **Frontend:** React 18, Vite, Axios, CSS (glassmorphism)
- **Backend:** Python Flask 3.0+, Flask-CORS, Flask-Limiter
- **ML:** scikit-learn (Random Forest), NumPy, Pandas, joblib
- **DevOps:** Docker, Docker Compose

### Features
- Interactive storytelling approach with 21 real-life scenarios
- Real-time ML-powered predictions
- Category-wise scoring (Stress, Anxiety, Depression)
- Personalized recommendations
- Rate-limited API (200/day, 50/hour, 10/min)
- Docker-ready deployment

### Project Structure
```
Psychology-Prediction-System/
├── backend/
│   ├── app.py              # Flask API server
│   ├── requirements.txt    # Python dependencies
│   ├── .env.example        # Environment variables
│   └── Dockerfile
├── frontend/
│   ├── src/
│   │   ├── App.jsx         # Main app with state management
│   │   ├── main.jsx        # Entry point
│   │   └── index.css       # Glassmorphism styles
│   ├── public/
│   ├── index.html
│   ├── package.json
│   ├── vite.config.js
│   └── Dockerfile
├── model/
│   ├── train_model.py      # ML training pipeline
│   ├── generate_data.py    # Synthetic data generator
│   └── model.pkl           # Trained model
├── docker-compose.yml
└── README.md
```

### Installation

#### Option 1: Docker (Recommended)
```bash
docker compose up --build
# Frontend: http://localhost:5173
# Backend API: http://localhost:5000
```

#### Option 2: Manual Setup

**Backend:**
```bash
cd backend
python -m venv venv
# Windows: .\venv\Scripts\Activate
# Linux/Mac: source venv/bin/activate
pip install -r requirements.txt
python app.py
# Runs on http://localhost:5000
```

**Frontend:**
```bash
cd frontend
npm install
npm run dev
# Runs on http://localhost:5173
```

### API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/health` | GET | Health check |
| `/api/predict` | POST | Submit 21 answers (values 0-3) for prediction |

**Prediction Request:**
```json
{
  "answers": [0, 1, 2, 1, 3, 2, 1, 0, 1, 2, 3, 2, 1, 0, 1, 2, 3, 1, 0, 2, 1]
}
```

**Prediction Response:**
```json
{
  "prediction": "Stress",
  "stress_score": 12,
  "anxiety_score": 8,
  "depression_score": 5,
  "max_possible_score": 21,
  "recommendation": "Practice relaxation techniques like deep breathing...",
  "timestamp": 1234567890
}
```

### ML Model
- Algorithm: Random Forest (selected from RF, Gradient Boosting, SVM)
- Dataset: 1000 synthetic records with rule-based labeling
- Accuracy: ~95%
- Features: 21 questions mapped to Stress (7), Anxiety (8), Depression (7)
- Response scale: 0 (Calm) to 3 (Very Distressed)

### Response Categories
| Value | Label | Description |
|-------|-------|-------------|
| 0 | Calm | "I would handle this easily" |
| 1 | Mildly Concerned | "I would feel some worry" |
| 2 | Moderately Stressed | "I would be quite anxious" |
| 3 | Very Distressed | "I would feel overwhelmed" |

### ⚠️ Disclaimer
This is a screening/demo tool, not a clinical diagnosis. Always consult a mental health professional for medical advice.
