from app.services.data_loader import load_telco_data
import json

FEATURE_COLUMNS = [
    "gender",
    "SeniorCitizen",
    "Partner",
    "Dependents",
    "tenure",
    "PhoneService",
    "MultipleLines",
    "InternetService",
    "OnlineSecurity",
    "OnlineBackup",
    "DeviceProtection",
    "TechSupport",
    "StreamingTV",
    "StreamingMovies",
    "Contract",
    "PaperlessBilling",
    "PaymentMethod",
    "MonthlyCharges",
    "TotalCharges",
]




def get_customer_data(customer_id: str) -> dict:
    # 🔥 FIX: Handle case where MCP passes JSON string instead of plain ID
    if isinstance(customer_id, str) and customer_id.strip().startswith("{"):
        try:
            parsed = json.loads(customer_id)
            customer_id = parsed.get("customer_id")
        except Exception:
            pass  # fallback to original value if parsing fails

    # Optional debug (remove later)
    print("DEBUG customer_id:", customer_id, type(customer_id))

    df = load_telco_data()
    match = df[df["customerID"] == customer_id]

    if match.empty:
        raise ValueError(f"Customer ID '{customer_id}' not found.")

    row = match.iloc[0]
    return {
        "customerID": row["customerID"],
        "features": {col: row[col] for col in FEATURE_COLUMNS}
    }