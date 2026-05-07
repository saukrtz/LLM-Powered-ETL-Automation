import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

def generate_large_dataset(num_records=10000):
    print(f"Generating {num_records} records...")
    
    data = {
        "transaction_id": range(1, num_records + 1),
        "account_id": [random.randint(1001, 1100) for _ in range(num_records)],
        "amount": [round(random.uniform(10, 1500), 2) for _ in range(num_records)],
        "transaction_type": [random.choice(["credit", "debit"]) for _ in range(num_records)],
        "transaction_date": [(datetime(2024, 1, 1) + timedelta(days=random.randint(0, 30))).strftime("%Y-%m-%d") for _ in range(num_records)],
        "currency": [random.choice(["USD", "EUR", "GBP"]) for _ in range(num_records)]
    }
    
    # Introduce some duplicates
    df = pd.DataFrame(data)
    duplicates = df.sample(n=100)
    df = pd.concat([df, duplicates], ignore_index=True)
    
    # Introduce some missing values
    df.loc[df.sample(frac=0.05).index, "amount"] = np.nan
    
    df.to_csv("data/transactions.csv", index=False)
    print(f"Successfully created data/transactions.csv with {len(df)} records.")

if __name__ == "__main__":
    generate_large_dataset(10000)
