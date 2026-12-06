
import numpy as np

def validate_sales_data(df):

    errors = []

    # Required columns
    required_columns = [
        "transaction_id",
        "date",
        "county",
        "branch",
        "product_id",
        "unit_price",
        "unit_cost",
        "quantity",
        "revenue",
        "profit"
    ]

    # Check whether required columns exist
    missing_columns = [
        column
        for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        errors.append(
            f"Missing columns: {missing_columns}"
        )
        return errors

    # Check whether dataset is empty
    if df.empty:
        errors.append("Dataset is empty.")

    # Check for duplicate transaction IDs
    if df["transaction_id"].duplicated().any():
        errors.append("Duplicate transaction IDs detected.")

    # Check for missing values
    if df[required_columns].isnull().any().any():
        errors.append("Missing values detected.")

    # Check for invalid prices
    if (df["unit_price"] <= 0).any():
        errors.append("Invalid unit prices detected.")

    # Check for invalid costs
    if (df["unit_cost"] < 0).any():
        errors.append("Negative unit costs detected.")

    # Check for invalid quantities
    if (df["quantity"] <= 0).any():
        errors.append("Invalid quantities detected.")

    # Check revenue calculations
    expected_revenue = (
        df["unit_price"]
        * df["quantity"]
        * (1 - df["discount_pct"])
    )

    if not np.allclose(
        df["revenue"],
        expected_revenue,
        atol=0.01
    ):
        errors.append("Revenue calculation mismatch.")

    # Check profit calculations
    expected_profit = (
        df["revenue"] - df["total_cost"]
    )

    if not np.allclose(
        df["profit"],
        expected_profit,
        atol=0.01
    ):
        errors.append("Profit calculation mismatch.")

    return errors