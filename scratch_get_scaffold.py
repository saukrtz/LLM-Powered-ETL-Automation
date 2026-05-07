import sys
import os

# Add src to path
sys.path.append(os.path.join(os.getcwd(), 'src'))
from utils.llm_helper import get_llm_response

prompt = """
Generate a modular Python ETL pipeline with:
- load_data
- clean_data
- transform_data
- fraud_detection
- save_data
- Proper docstrings and error handling
- Create project folder structure

Context: Banking domain. 
Data contains: transaction_id, account_id, amount, transaction_type, transaction_date.
Cleaning: Remove duplicates, handle missing 'amount' with 0.
Fraud: Flag amount > 800.
Aggregation: Total amount per account.

Please provide the code for each file: load.py, transform.py, fraud.py, save.py, and main.py.
Format the output as a JSON object where keys are filenames and values are the code content.
"""

response = get_llm_response(prompt)
print(response)
