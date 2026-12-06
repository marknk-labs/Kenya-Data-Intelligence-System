import pandas as pd
import numpy as np

def dataset_overview(df):
    print("\n========== DATASET OVERVIEW ==========")

    # Dataset dimensions
    print("\n1. Dataset Dimensions:")

    print(f"Total transactions: {df.shape[0]}")
    print(f"Total columns: {df.shape[1]}")

    #column information
    print("\n2. Dataset Columns:")
    print(df.columns.tolist())

    #Data types
    print("\n3. Data Types:")
    print(df.dtypes)

    #Statistical summary
    print("\n4. Statistical Summary:")
    print(df.describe())

    #missing values
    print("\n5. Missing Values:")
    print(df.isnull().sum())

    print("========== END OF OVERVIEW ==========")

def county_sales_analysis(df):
    print("\n========== COUNTY SALES ANALYSIS ==========")
    county_sales = df.groupby("county").agg(
        total_revenue = ("revenue","sum"),
        total_profit = ("profit", "sum"),
        total_transactions = ("transaction_id", "count"),
        average_revenue = ("revenue","mean" )
    )

    #Sort counties by revenue
    county_sales = county_sales.sort_values(
        by = "total_revenue",
        ascending = False
    )

    print(county_sales.round(2))

    print("\nTop Perfoming County:")
    print(county_sales["total_revenue"].idxmax())

    print("\nLowest Perfoming County:")
    print(county_sales["total_revenue"].idxmin())

    return county_sales

def product_sales_analysis(df):
    print("\n========== PRODUCT SALES ANALYSIS ==========")

    product_sales = df.groupby("product_name").agg(
        units_sold = ("quantity", "sum"),
        total_revenue = ("revenue", "sum"),
        total_profit = ("profit", "sum")
    )

    product_sales = product_sales.sort_values(
        by = "total_revenue",
        ascending = False
    )

    print(product_sales.round(2))

    print("\nBest Selling Product:")
    print(product_sales["units_sold"].idxmax())

    print("\nMost Profitable Product:")
    print(product_sales["total_profit"].idxmax())

    return product_sales

def payment_method_analysis(df):
    print("\n========== PAYMENT METHOD ANALYSIS ==========")

    payment_analysis = df.groupby("payment_method").agg(
        total_transactions = ("transaction_id", "count"),
        total_revenue = ("revenue","sum")
    )

    payment_analysis = payment_analysis.sort_values(
        by = "total_revenue",
        ascending = False
    )

    print(payment_analysis.round(2))
    print(f"\nMost Popular Payment Method:")
    print(payment_analysis["total_transactions"].idxmax())

    return payment_analysis

def branch_perfomance_analysis(df):
    print("\n=========== BRANCH PERFOMANCE ===========")

    branch_perfomance = df.groupby("branch").agg(
        total_revenue = ("revenue","sum"),
        total_profit = ("profit", "sum"),
        transactions = ("transaction_id", "count")
    )

    branch_perfomance = branch_perfomance.sort_values(
        by = "total_revenue",
        ascending = False
    )

    print(branch_perfomance.round(2))
    print("\nBest Perfoming Branch:")
    print(branch_perfomance["total_revenue"].idxmax())

    return branch_perfomance

def sales_channel_analysis(df):
    print("\n============ SALES CHANNEL ANALYSIS ============")

    channel_analysis = df.groupby("sales_channel").agg(
        total_revenue = ("revenue","sum"),
        total_profit = ("profit","sum"),
        transactions = ("transaction_id", "count"),
        average_revenue = ("revenue", "mean")
    )

    print(channel_analysis.round(2))
    return channel_analysis

def monthly_sales_analysis(df):
    print("\n============ MONTHLY SALES ANALYSIS ============")

    # working with a copy of the dataset
    df = df.copy()

    #converting transaction dates to datetime format
    df["date"] = pd.to_datetime(
        df["date"]
    )

    #extracting the month from each ttransacion date
    df["month"] = df["date"].dt.to_period("M")

    #grouping transactions by month
    monthly_sales = df.groupby("month").agg(
        total_revenue = ("revenue", "sum"),
        total_profit = ("profit", "sum"),
        total_transactions = ("transaction_id", "count")
    )

    #arranging months chronologically
    monthly_sales = monthly_sales.sort_index()

    print("\nMothly Perfomance:")
    print(monthly_sales.round(2))

    best_month = monthly_sales["total_revenue"].idxmax()

    print("\nBest Perfoming Month:")
    print(best_month)

    lowest_month = monthly_sales["total_revenue"].idxmin()

    print("\nLowest Perfoming Month:")
    print(lowest_month)

    return monthly_sales

##CORRELATION ANALYSIS
def correlation_analysis(df):
    print("\n============== CORRELATION ANALYSIS ==============")

    # selecting the numerical columns needed
    numerical_data = df[
        ["quantity", "revenue", "profit", "discount_pct"]
    ]

    # Calculate correlations
    correlation_matrix = numerical_data.corr()

    print("\nCorrelation Matrix:")
    print(correlation_matrix.round(2))

    # Examine specific calculations
    print("\nKey Relationships:")

    print(
        "Quantity vs Revenue:", 
        round(correlation_matrix.loc["quantity", "revenue"],2)
    )

    print(
        "Revenue vs Profit:",
        round(correlation_matrix.loc["revenue", "profit"], 2)
    )

    print(
        "Discount vs profit:",
        round(correlation_matrix.loc["discount_pct", "profit"],2)
    )

    return correlation_matrix
