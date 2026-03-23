def explain_churn(features: dict, churn_probability: float) -> dict:
    reasons = []

    if features.get("Contract") == "Month-to-month":
        reasons.append("Customer is on a month-to-month contract, which is commonly associated with higher churn risk.")

    if float(features.get("MonthlyCharges", 0)) > 80:
        reasons.append("Monthly charges are relatively high.")

    if float(features.get("tenure", 0)) < 12:
        reasons.append("Customer tenure is short, which can indicate lower loyalty.")

    if features.get("TechSupport") == "No":
        reasons.append("Customer does not have tech support service.")

    if features.get("OnlineSecurity") == "No":
        reasons.append("Customer does not have online security service.")

    if not reasons:
        reasons.append("No single dominant risk factor was detected; the score appears driven by a combination of features.")

    return {
        "top_factors": reasons[:3],
        "summary": f"Predicted churn probability is {churn_probability:.2%}."
    }