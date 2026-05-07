import logging
import os
from load import load_data
from transform import clean_data, aggregate_data
from fraud import detect_fraud
from save import save_data

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def run_pipeline():
    logging.info("Starting Banking Data Pipeline...")
    
    # Paths
    input_path = "data/transactions.csv"
    clean_output_path = "output/clean.csv"
    agg_output_path = "output/agg.csv"
    
    try:
        # 1. Load
        df = load_data(input_path)
        
        # 2. Clean
        df = clean_data(df)
        
        # 3. Detect Fraud
        df = detect_fraud(df)
        
        # 4. Aggregate
        agg_df = aggregate_data(df)
        
        # 5. Save
        save_data(df, clean_output_path)
        save_data(agg_df, agg_output_path)
        
        logging.info("Pipeline completed successfully!")
        
    except Exception as e:
        logging.critical(f"Pipeline failed: {e}")

if __name__ == "__main__":
    run_pipeline()
