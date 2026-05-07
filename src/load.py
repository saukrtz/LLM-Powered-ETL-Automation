import pandas as pd
import logging
import os

REQUIRED_COLUMNS = ["transaction_id", "account_id", "amount", "transaction_type"]

def load_data(file_path: str) -> pd.DataFrame:
    """
    Load transaction data from a CSV file and validate schema.
    """
    if not os.path.exists(file_path):
        logging.error(f"File not found: {file_path}")
        raise FileNotFoundError(f"The file {file_path} does not exist.")
    
    try:
        df = pd.read_csv(file_path)
        
        # Schema Validation
        missing_cols = [col for col in REQUIRED_COLUMNS if col not in df.columns]
        if missing_cols:
            error_msg = f"Missing required columns: {missing_cols}"
            logging.error(error_msg)
            raise ValueError(error_msg)
            
        logging.info(f"Successfully loaded and validated {len(df)} records from {file_path}")
        return df
    except Exception as e:
        logging.error(f"Data Load/Validation failed: {e}")
        raise
