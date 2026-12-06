import pandas as pd

from src.eda import(
    dataset_overview,
    county_sales_analysis,
    product_sales_analysis,
    payment_method_analysis,
    branch_perfomance_analysis,
    sales_channel_analysis,
    monthly_sales_analysis,
    correlation_analysis
)

# load cleaned dataset
df = pd.read_csv(
    "data/processed/kenya_sales_2025_cleaned.csv"
)

print("\nAvailable columns:")
print(df.columns.tolist())

# converting transaction date to datetime if the column exists
if "transaction_date" in df.columns:
    df["transaction_date"] = pd.to_datetime(
        df["transaction_date"]
    )

dataset_overview(df)
county_results = county_sales_analysis(df)
product_results = product_sales_analysis(df)
payment_results = payment_method_analysis(df)
branch_results = branch_perfomance_analysis(df)
channel_analysis = sales_channel_analysis(df)
monthly_results = monthly_sales_analysis(df)
correlation_results = correlation_analysis(df)
print("\nEDA COMPLETED SUCCESSFULLY!")