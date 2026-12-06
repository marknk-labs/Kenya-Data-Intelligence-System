import pandas as pd

from pathlib import Path

from src.data_cleaner import (
    inspect_data_quality,
    handle_missing_values,
    remove_duplicates
)

# Define file paths
raw_path = Path("data/raw/kenya_sales_2025.csv")
dirty_path = Path("data/raw/kenya_sales_2025_dirty.csv")
processed_path = Path("data/processed/kenya_sales_2025_cleaned.csv")

# Create processed folder if it doesn't exist
processed_path.parent.mkdir(parents=True, exist_ok=True)

# Load original dataset
df = pd.read_csv(raw_path)

# Create a separate copy
dirty_df = df.copy()

# Introduce missing values
dirty_df.loc[10:14, "branch"] = None
dirty_df.loc[20:24, "payment_method"] = None
dirty_df.loc[30:34, "quantity"] = None

# Introduce invalid values
dirty_df.loc[40, "quantity"] = -5
dirty_df.loc[41, "quantity"] = 0
dirty_df.loc[50, "discount_pct"] = 1.5

# Introduce duplicate transactions
dirty_df = pd.concat(
    [dirty_df, dirty_df.iloc[60:65]],
    ignore_index=True
)

# Save dirty dataset
dirty_df.to_csv(dirty_path, index=False)

print("Dirty dataset created successfully!")

# Inspect before cleaning
print("\n========== BEFORE CLEANING ==========")
inspect_data_quality(dirty_df)

# Handle missing values
dirty_df = handle_missing_values(dirty_df)

# Remove duplicates
dirty_df = remove_duplicates(dirty_df)

# Inspect after cleaning
print("\n========== AFTER CLEANING ==========")
inspect_data_quality(dirty_df)

# Save cleaned dataset
dirty_df.to_csv(processed_path, index=False)

print("\nCleaned dataset saved successfully!")

