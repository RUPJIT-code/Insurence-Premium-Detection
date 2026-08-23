# 🛡️ Insurance Premium Risk Classifier

A machine learning–powered REST API that predicts an individual's **insurance premium risk category** — **Low / Medium / High** — from demographic, health, and lifestyle attributes. Built with a scikit-learn Random Forest pipeline, served via FastAPI, containerized with Docker, and deployed live on AWS EC2.

🔗 **Live Demo:** [http://13.232.20.63:8000/](http://13.232.20.63:8000/)
📦 **Repo:** [github.com/RUPJIT-code/Insurence-Premium-Detection](https://github.com/RUPJIT-code/Insurence-Premium-Detection)

---

## 📌 Overview

Insurance underwriting relies on translating a mix of demographic, health, and lifestyle signals into a risk tier that drives premium pricing. This project automates that translation with a supervised classification model, then exposes it as a production-style inference service — not just a notebook.

**Highlights:**
- 🎯 Random Forest classifier achieving **90% test accuracy** and **0.90 macro F1-score**
- 🧠 Engineered domain features — BMI, lifestyle risk, age group, city tier — from raw user inputs
- 🔒 Strict request validation with Pydantic (typed fields, bounded ranges, enum-restricted categories)
- 📊 API returns not just a predicted class, but a **confidence score** and the **full class-probability distribution** — enabling interpretable, risk-based decision support
- 🐳 Containerized with Docker and deployed on AWS EC2 as a live, publicly accessible service

---

## 🧰 Tech Stack

| Layer | Technology |
|---|---|
| Language | Python 3.13 |
| ML / Modeling | scikit-learn (`RandomForestClassifier`, `Pipeline`, `ColumnTransformer`, `OneHotEncoder`) |
| API Framework | FastAPI |
| Data Validation | Pydantic v2 |
| Templating | Jinja2 (demo UI) |
| Containerization | Docker |
| Deployment | AWS EC2 |
| Data | pandas |

---

## 🏗️ How It Works

### 1. Input
The client sends **raw, human-friendly attributes** — no manual feature engineering required on the consumer side:

| Field | Type | Description |
|---|---|---|
| `age` | int | Age of the user (1–90) |
| `weight` | float | Weight in kg |
| `height` | float | Height in meters (0–2.5) |
| `income_lpa` | float | Annual income in LPA |
| `smoker` | bool | Whether the user smokes |
| `city` | str | City of residence |
| `occupation` | str | One of: `retired`, `freelancer`, `student`, `government_job`, `business_owner`, `unemployed`, `private_job` |

### 2. Feature Engineering (server-side, automatic)
The API derives the model's actual input features from the raw fields above, so the feature-engineering logic lives in exactly **one place** and is applied identically on every request:

- **`bmi`** = `weight / height²`
- **`lifestyle_risk`** — `high` if smoker *and* BMI > 30; `medium` if smoker *or* BMI > 27; else `low`
- **`age_group`** — `young` (< 25), `adult` (< 45), `middle_aged` (< 60), `senior` (≥ 60)
- **`city_tier`** — `1` for major metros, `2` for secondary cities, `3` otherwise (lookup-based)

### 3. Prediction
These 6 engineered features (`bmi`, `age_group`, `lifestyle_risk`, `city_tier`, `income_lpa`, `occupation`) are passed through a trained scikit-learn `Pipeline`:

```
Pipeline(steps=[
    ('preprocessor', ColumnTransformer(transformers=[
        ('cat', OneHotEncoder(), ['age_group', 'lifestyle_risk', 'occupation', 'city_tier']),
        ('num', 'passthrough', ['bmi', 'income_lpa'])
    ])),
    ('classifier', RandomForestClassifier(random_state=42))
])
```

### 4. Output
The API returns the predicted risk category, a confidence score, and the full probability distribution across all classes:

```json
{
  "response": {
    "predicted_category": "Medium",
    "confidence": 0.7423,
    "class_probabilities": {
      "High": 0.1123,
      "Low": 0.1454,
      "Medium": 0.7423
    }
  }
}
```

---

## 📁 Project Structure

```
Insurence-Premium-Detection/
├── app.py                       # FastAPI application & route definitions
├── model/
│   ├── model.pkl                 # Trained scikit-learn Pipeline (preprocessing + classifier)
│   └── predict.py                # Model loading and inference logic
├── schema/
│   ├── user_input.py             # Pydantic request schema + computed feature-engineering fields
│   └── predict_response.py       # Pydantic response schema
├── config/
│   └── city_tier.py              # Tier-1 / Tier-2 city lookup lists
├── templates/
│   └── index.html                # Demo web UI
├── Dockerfile                    # Container build definition
├── requirements.txt              # Python dependencies
└── README.md
```

---

## 🚀 API Reference

### `GET /`
Serves the demo web UI.

### `GET /health`
Health check — returns model load status and version.

```json
{
  "status": "OK",
  "version": "1.0.0",
  "model_loaded": true
}
```

### `POST /predict`
Predicts the insurance premium risk category for a given user profile.

**Request body:**
```json
{
  "age": 34,
  "weight": 78,
  "height": 1.75,
  "income_lpa": 12.5,
  "smoker": false,
  "city": "Mumbai",
  "occupation": "private_job"
}
```

**Response:**
```json
{
  "response": {
    "predicted_category": "Low",
    "confidence": 0.82,
    "class_probabilities": {
      "High": 0.03,
      "Low": 0.82,
      "Medium": 0.15
    }
  }
}
```

**Example (cURL):**
```bash
curl -X POST "http://13.232.20.63:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{
        "age": 34,
        "weight": 78,
        "height": 1.75,
        "income_lpa": 12.5,
        "smoker": false,
        "city": "Mumbai",
        "occupation": "private_job"
      }'
```

Interactive Swagger docs are auto-generated by FastAPI and available at:
`http://13.232.20.63:8000/docs`

---

## 🧪 Model Performance

| Metric | Score |
|---|---|
| Test Accuracy | **90%** |
| Macro F1-Score | **0.90** |
| Algorithm | Random Forest Classifier |
| Classes | Low / Medium / High |

The model was trained on a Kaggle dataset of policyholder attributes, with engineered features designed to capture real underwriting risk signals (e.g., the compounding effect of smoking and high BMI).

---

## 💻 Running Locally

### Prerequisites
- Python 3.13+
- pip

### Setup

```bash
# Clone the repository
git clone https://github.com/RUPJIT-code/Insurence-Premium-Detection.git
cd Insurence-Premium-Detection

# Install dependencies
pip install -r requirements.txt

# Run the API
uvicorn app:app --host 0.0.0.0 --port 8000
```

The app will be available at `http://localhost:8000`, with Swagger docs at `http://localhost:8000/docs`.

---

## 🐳 Running with Docker

```bash
# Build the image
docker build -t insurance-premium-classifier .

# Run the container
docker run -p 8000:8000 insurance-premium-classifier
```

The app will be available at `http://localhost:8000`.

---

## ☁️ Deployment

This project is deployed on an **AWS EC2** instance using Docker:

1. Docker image built and run on the EC2 instance
2. Port `8000` opened in the security group for public access
3. FastAPI served via `uvicorn` bound to `0.0.0.0:8000` inside the container

---

## 🔮 Future Improvements

- [ ] Add automated unit tests for feature-engineering logic and the `/predict` endpoint
- [ ] Add CI/CD pipeline (GitHub Actions) for automated testing and deployment
- [ ] Serve behind HTTPS with a reverse proxy (nginx) and a proper domain
- [ ] Add model versioning and a structured retraining pipeline
- [ ] Add request logging and monitoring/alerting
- [ ] Move hardcoded configuration (city tier lists, deployment IPs) into environment variables

---

## 👤 Author

**Rupjit Das**
GitHub: [@RUPJIT-code](https://github.com/RUPJIT-code)

---

## 📄 License

This project is open source and available for educational and portfolio purposes.
