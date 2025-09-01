#!/usr/bin/env python3.9
import pandas as pd
import os

def load_major_terms():
    """Load Excel data: use relative path to adapt to Render environment"""
    # Key: Get Excel path in project root (avoid hardcoding absolute paths)
    excel_path = os.path.join(os.path.dirname(__file__), "12 major-terms.xlsx")
    
    # Verify file existence (easy to troubleshoot path issues on Render)
    if not os.path.exists(excel_path):
        raise FileNotFoundError(f"Excel file not found! Path: {excel_path}, please confirm the file is in the project root")
    
    # Read Excel (original logic unchanged; ensure sheet name is correct, your file uses "Sheet1")
    try:
        df = pd.read_excel(excel_path, sheet_name="Sheet1")
        # Optional: Filter empty rows/columns (avoid data anomalies)
        df = df.dropna(how="all", axis=0).dropna(how="all", axis=1)
        print(f"[INFO] Successfully loaded Excel: {df.shape[0]} rows, {df.shape[1]} terms")
        return df
    except Exception as e:
        raise Exception(f"Failed to read Excel: {str(e)}")

# Local test entry (retained for local verification)
if __name__ == "__main__":
    try:
        df = load_major_terms()
        print(f"[TEST] Columns: {list(df.columns)}, First 3 rows:\n{df.head(3)}")
    except Exception as e:
        print(f"[TEST] Failed: {str(e)}")