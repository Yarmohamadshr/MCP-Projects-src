import shap
import joblib
import pandas as pd

MODEL_PATH = "models/churn_pipeline.pkl"

_model = None


def load_model():
    global _model
    if _model is None:
        _model = joblib.load(MODEL_PATH)
    return _model


def compute_shap_values(features: dict):

    model = load_model()

    X = pd.DataFrame([features])

    # transform
    X_transformed = model.named_steps["preprocessor"].transform(X)

    clf = model.named_steps["classifier"]

    explainer = shap.TreeExplainer(clf)

    shap_values = explainer(X_transformed)

    return shap_values, X