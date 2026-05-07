# Banking Data Pipeline

## Overview
This is a production-ready ETL pipeline designed to process daily banking transactions. It performs data ingestion, cleaning, high-value transaction detection (fraud flagging), and account-level aggregation.

## Project Structure
- `data/`: Contains raw input files (`transactions.csv`).
- `src/`: Modular Python source code.
  - `load.py`: Data ingestion logic.
  - `transform.py`: Cleaning and aggregation.
  - `fraud.py`: Fraud detection logic.
  - `save.py`: Output handlers.
  - `main.py`: Orchestration script.
- `output/`: Processed data results.
- `tests/`: Unit tests using `pytest`.

## Setup
1. Ensure Python 3.x is installed.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Execution Steps
To run the pipeline:
```bash
python src/main.py
```

## Unit Testing
To run tests:
```bash
pytest tests/test_pipeline.py
```

## Output
- `output/clean.csv`: Cleaned transaction data with a `is_fraud` flag.
- `output/agg.csv`: Total transaction amounts aggregated per `account_id`.
