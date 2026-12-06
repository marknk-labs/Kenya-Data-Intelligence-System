import numpy as np
import pandas as pd

def inspect_data_quality(df):
    print("\n========== DATA QUALITY REPORT ==========")

    #  Dataset dimensions
    print("\n1.Dataset Shape.")
    print(f"Rows: {df.shape[0]}")
    print(f"Columns: {df.shape[1]}")

    # Missing values
    print("\n2. Missing values")
    missing_values = df.isnull().sum()
    print(missing_values[missing_values>0])



    # Duplicate records
    print("\n3. Duplicate records")
    print(df.duplicated().sum())

    # Data types
    print("\n4. Data Types")
    print(df.dtypes)

    # Numerical Summary
    print("\n5. Numerical Summary")
    print(df.describe())

def handle_missing_values(df):
    print("\nHandling missing values...")

    # Check missing values before cleaning
    print("\nMissing values before cleaning:")
    print(df.isnull().sum())

    #Fill missing branch values
    df["branch"] = df["branch"].fillna("Unknown")

    # Fill missing payment methods
    df["payment_method"] = df["payment_method"].fillna("Unknown")

    # Fill missing quantities using the median
    median_quantity = df["quantity"].median()
    df["quantity"] = df["quantity"].fillna(median_quantity)

    # Check missing values after cleaning
    print("\nMissing values after cleaning:")
    print(df.isnull().sum())

    return df

def remove_duplicates(df):
    print("\nChecking for duplicate transactions...")
    duplicates = df.duplicated(subset=["transaction_id"]).sum()
    print(f"Duplicate transactions found: {duplicates}")

        # Remove duplicates trasaction ids
    df = df.drop_duplicates(
        subset =["transaction_id"],
        keep = "first"
    )    
    print(f"Records remaining: {len(df)}")
    return df

    print("\n========== END OF REPORT ==========")