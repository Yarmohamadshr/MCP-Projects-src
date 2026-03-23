from pathlib import Path
import pandas as pd

DATA_PATH = Path("data/WA_Fn-UseC_-Telco-Customer-Churn.csv")


def load_telco_data() -> pd.DataFrame:
    df = pd.read_csv(DATA_PATH)

    # Clean TotalCharges: in this dataset it may contain blanks
    df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
    df["TotalCharges"] = df["TotalCharges"].fillna(df["MonthlyCharges"])

    # Ensure target is numeric for training
    df["Churn"] = df["Churn"].map({"Yes": 1, "No": 0})

    return df