import pandas as pd
from src.statistical_analysis import descriptive_statistics
from src.statistical_analysis import revenue_distribution_analysis
from src.statistical_analysis import revenue_confidence_interval
from src.statistical_analysis import hypothesis_testing
from src.statistical_analysis import compare_sales_channel
from src.statistical_analysis import compare_county_revenue
from src.statistical_analysis import generate_statistical_report

#load cleaned dataset
df = pd.read_csv(
    "data/processed/kenya_sales_2025_cleaned.csv"
)

#run descriptive statistics
statistics_results = descriptive_statistics(df)
distribution_results = revenue_distribution_analysis(df)
confidence_results = revenue_confidence_interval(df)
hypothesis_results = hypothesis_testing(df)
channel_results = compare_sales_channel(df)
county_results = compare_county_revenue(df)
report = generate_statistical_report(df)