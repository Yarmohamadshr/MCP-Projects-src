_model = None

def load_model():
    global _model
    if _model is None:
        import joblib
        _model = joblib.load("models/churn_pipeline.pkl")
    return _model


def predict_churn(features: dict):

    import pandas as pd

    if "features" in features:
        features = features["features"]

    model = load_model()

    X = pd.DataFrame([features])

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