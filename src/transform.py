import pandas as pd
import logging

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Remove duplicates and handle missing values.
    Includes optimization: 
    1. Datetime conversion.
    2. Category conversion for low-cardinality strings (Memory optimization).
    """
    try:
        # Remove duplicates
        initial_count = len(df)
        df = df.drop_duplicates()
        logging.info(f"Dropped {initial_count - len(df)} duplicate records.")
        
        # Handle missing amount
        df["amount"] = df["amount"].fillna(0)
        
        # Optimization: Datetime conversion
        if "transaction_date" in df.columns:
            df["transaction_date"] = pd.to_datetime(df["transaction_date"])
            
        # Optimization: Categorical types for better performance/memory
        for col in ["transaction_type", "currency"]:
            if col in df.columns:
                df[col] = df[col].astype("category")
                logging.info(f"Optimized column '{col}' by converting to category type.")
            
        return df
    except Exception as e:
        logging.error(f"Error in cleaning data: {e}")
        raise

def aggregate_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Aggregate total transaction amount per account and currency.
    """
    try:
        # Group by both account_id and currency to avoid summing different currencies
        group_cols = ["account_id"]
        if "currency" in df.columns:
            group_cols.append("currency")
            
        agg_df = df.groupby(group_cols)["amount"].sum().reset_index()
        logging.info(f"Aggregated data for {len(agg_df)} unique account-currency combinations.")
        return agg_df
    except Exception as e:
        logging.error(f"Error in aggregating data: {e}")
        raise
