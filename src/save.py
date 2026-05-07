import pandas as pd
import logging
import os

def save_data(df: pd.DataFrame, file_path: str):
    """
    Save DataFrame to a CSV file.
    """
    try:
        # Ensure directory exists
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        
        df.to_csv(file_path, index=False)
        logging.info(f"Successfully saved data to {file_path}")
    except Exception as e:
        logging.error(f"Error saving data to {file_path}: {e}")
        raise
