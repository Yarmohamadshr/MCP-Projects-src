def get_customer_data(customer_id: str):
    import pandas as pd

    df = pd.read_csv("data/telco.csv")

    row = df[df["customerID"] == customer_id]

    if row.empty:
        return {"error": f"Customer {customer_id} not found"}

    row = row.iloc[0]

    return {
        "customerID": customer_id,
        "features": row.to_dict()
    }