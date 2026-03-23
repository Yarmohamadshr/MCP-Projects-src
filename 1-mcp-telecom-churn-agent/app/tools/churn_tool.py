from pathlib import Path
import joblib
import pandas as pd

MODEL_PATH = Path("models/churn_pipeline.pkl")

_model = None


def load_model():
    global _model
    if _model is None:
        _model = joblib.load(MODEL_PATH)
    return _model


def predict_churn(features: dict) -> dict:
    import pandas as pd

    # 🔥 Handle nested case
    if "features" in features:
        features = features["features"]

    X = pd.DataFrame([features])

    model = load_model()
    prob = float(model.predict_proba(X)[0][1])

    if prob >= 0.7:
        risk = "high"
    elif prob >= 0.4:
        risk = "medium"
    else:
        risk = "low"

    return {
        "churn_probability": round(prob, 4),
        "risk_label": risk
    }