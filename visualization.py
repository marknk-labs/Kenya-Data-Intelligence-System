import pandas as pd

from src.visualizations import (
    plot_county_revenue,
    plot_product_perfomance,
    plot_monthly_revenue,
    plot_payment_distribution,
    plot_sales_channel_comparison,
    plot_correlation_heatmap
)

#load cleaned dataset
df = pd.read_csv(
    "data/processed/kenya_sales_2025_cleaned.csv"
)

plot_county_revenue(df)
product_results = plot_product_perfomance(df)
monthly_results = plot_monthly_revenue(df)
payment_results = plot_payment_distribution(df)
channel_results = plot_sales_channel_comparison(df)
correlation_results = plot_correlation_heatmap(df)
print(df.columns.tolist())