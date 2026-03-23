def recommend_action(features: dict, churn_result: dict, explanation: dict) -> dict:
    prob = churn_result["churn_probability"]

    if prob < 0.4:
        return {
            "recommended_action": "No immediate retention action needed.",
            "reason": "Customer is currently low risk.",
        }

    if features.get("Contract") == "Month-to-month" and float(features.get("MonthlyCharges", 0)) > 80:
        return {
            "recommended_action": "Offer a discounted 1-year contract or bundle plan.",
            "reason": "High charges plus month-to-month status suggest price sensitivity and low commitment.",
        }

    if float(features.get("tenure", 0)) < 12:
        return {
            "recommended_action": "Provide onboarding outreach and an early loyalty incentive.",
            "reason": "Newer customers often need stronger engagement to reduce churn risk.",
        }

    return {
        "recommended_action": "Trigger proactive retention outreach with a personalized service review.",
        "reason": "Customer shows moderate to high churn risk based on profile and predicted score.",
    }