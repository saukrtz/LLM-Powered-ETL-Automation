import pandas as pd
import logging

def detect_fraud(df: pd.DataFrame, threshold: float = 800.0) -> pd.DataFrame:
    """
    Flag high-value transactions as potential fraud.
    """
    try:
        df["is_fraud"] = df["amount"] > threshold
        fraud_count = df["is_fraud"].sum()
        logging.info(f"Flagged {fraud_count} transactions as high-value ( > {threshold}).")
        return df
    except Exception as e:
        logging.error(f"Error in fraud detection: {e}")
        raise
