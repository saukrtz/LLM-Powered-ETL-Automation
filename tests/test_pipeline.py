import pytest
import pandas as pd
import os
import sys

# Add src to path
sys.path.append(os.path.join(os.getcwd(), 'src'))

from load import load_data
from transform import clean_data, aggregate_data
from fraud import detect_fraud

def test_data_loading():
    """Test if data loads correctly from CSV"""
    df = load_data("data/transactions.csv")
    assert not df.empty
    assert "transaction_id" in df.columns

def test_cleaning_logic():
    """Test duplicate removal and null handling"""
    data = {
        "transaction_id": [1, 1, 2],
        "account_id": [1001, 1001, 1002],
        "amount": [500, 500, None],
        "transaction_date": ["2024-01-01", "2024-01-01", "2024-01-02"]
    }
    df = pd.DataFrame(data)
    cleaned_df = clean_data(df)
    
    # Assert duplicates removed
    assert len(cleaned_df) == 2
    # Assert NaN filled with 0
    assert cleaned_df.iloc[1]["amount"] == 0

def test_fraud_detection():
    """Test if high-value transactions are flagged"""
    data = {"amount": [100, 900]}
    df = pd.DataFrame(data)
    df = detect_fraud(df)
    assert df.iloc[0]["is_fraud"] == False
    assert df.iloc[1]["is_fraud"] == True

def test_aggregation():
    """Test if totals per account and currency are correct"""
    data = {
        "account_id": [1001, 1001, 1002, 1001],
        "amount": [500, 200, 300, 50],
        "currency": ["USD", "USD", "EUR", "EUR"]
    }
    df = pd.DataFrame(data)
    agg_df = aggregate_data(df)
    
    # Check 1001 USD total (500 + 200 = 700)
    total_1001_usd = agg_df[(agg_df["account_id"] == 1001) & (agg_df["currency"] == "USD")]["amount"].values[0]
    assert total_1001_usd == 700
    
    # Check 1001 EUR total (50)
    total_1001_eur = agg_df[(agg_df["account_id"] == 1001) & (agg_df["currency"] == "EUR")]["amount"].values[0]
    assert total_1001_eur == 50
