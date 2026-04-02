def explain_churn(features: dict, churn_probability: float):
    import shap
    import joblib
    import pandas as pd

    if "features" in features:
        features = features["features"]

    model = joblib.load("models/churn_pipeline.pkl")

    X = pd.DataFrame([features])
    X_transformed = model.named_steps["preprocessor"].transform(X)

    clf = model.named_steps["classifier"]
    explainer = shap.TreeExplainer(clf)

    shap_values = explainer(X_transformed)

    values = shap_values.values[0]
    feature_names = X.columns

    importance = sorted(
        zip(feature_names, values),
        key=lambda x: abs(x[1]),
        reverse=True
    )[:3]

    explanations = []

    for f, val in importance:
        if val > 0:
            explanations.append(f"{f} increases churn risk")
        else:
            explanations.append(f"{f} decreases churn risk")

    return {
        "top_factors": explanations,
        "summary": f"Churn probability: {churn_probability:.2%}"
    }