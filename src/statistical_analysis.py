import pandas as pd
import numpy as np
from scipy import stats
from pathlib import Path

def descriptive_statistics(df):
    print("\nGENERATING DESCRIPTIVE STATISTICS...")

    #selecting important numerical columns
    numerical_columns = [
        "quantity",
        "revenue",
        "profit",
        "discount_pct"
    ]

    #calculating descriptive statistics
    summary = df[numerical_columns].describe().T

    # adding median and mean
    summary["median"] = df[numerical_columns].median()
    summary["mode"] = df[numerical_columns].mode().iloc[0]

    print("\nDESCRIPTIVE STATISTICS SUMMARY:")
    print(summary.round(2))

    #saving 
    summary.to_csv("reports/descriptive_statistics.csv")
    print("\nDescriptive statistics generated successfully!")
    return summary

def revenue_distribution_analysis(df):
    print("\nANALYSING REVENUE DISTRIBUTION...")

    revenue = df["revenue"]

    #calculating measures of variability
    revenue_range = revenue.max()-revenue.min()

    q1 = revenue.quantile(0.25)
    q3 = revenue.quantile(0.75)

    iqr = q3 - q1

    #skewness
    skewness = revenue.skew()
    #getting coefficient of variation
    cv = (revenue.std()/ revenue.mean())*100

    print("\nREVENUE DISTRIBUTION RESULTS:")
    print(f"Minimum Revenue: {revenue.min():.2f}")
    print(f"Maximum Revenue: {revenue.max():.2f}")
    print(f"Range: {revenue_range:.2f}")
    print(f"First Quartile(Q1): {q1:.2f}")
    print(f"Third Quartile(Q3): {q3:.2f}")
    print(f"Interquartile Range: {iqr:.2f}")
    print(f"Skewness: {skewness:.2f}")
    print(f"Coefficients of Variations: {cv:.2f}%")

    print("\nRevenue distribution analysis completed!")
    return {
        "range": revenue_range,
        "q1" : q1,
        "q3" : q3,
        "iqr" : iqr,
        "skewness" : skewness,
        "coefficient_of_variation" : cv
    }

def revenue_confidence_interval(df):
    print("\nCALCULATING REVENUE CONFIDENCE INTERVAL...")

    revenue = df["revenue"]

    #sample statistics
    sample_mean = revenue.mean()
    sample_std = revenue.std()
    sample_size = len(revenue)

    # Standard error
    standard_error = sample_std / np.sqrt(sample_size)

    # 95% confidence level
    confidence_level = 0.95

    # Calculate critical t-value
    t_critical = stats.t.ppf(
        (1 + confidence_level)/ 2,
        df = sample_size - 1
    )

    # calculate margin of error
    margin_of_error = t_critical * standard_error

    #Confidence interval
    lower_limit = sample_mean - margin_of_error
    upper_limit = sample_mean + margin_of_error

    print("\n95% CONFIDENCE INTERVAL RESULTS:")
    print(f"Sample Mean: KES {sample_mean:.2f}")
    print(f"Standard Error: {standard_error:.2f}")
    print(f"Margin of Error: {margin_of_error:.2f}")
    print(f"Lower Limit: KES {lower_limit:.2f}")
    print(f"Upper Limit: KES {upper_limit:.2f}")

    print("\nConfidence interval calculated successfully!")

    return lower_limit, upper_limit

def hypothesis_testing(df):
    print("\nPERFOMING HYPOTHESIS TESTING...")

    revenue = df["revenue"]

    #our assumed population mean
    hypothesised_mean = 25000

    # perfom one sample t-test
    t_statistic, p_value = stats.ttest_1samp(
        revenue,
        popmean= hypothesised_mean
    )

    #significant level
    alpha = 0.05

    print("\nHYPOTHESIS TEST RESULTS:")
    print(f"Hypothesized Mean: KES {hypothesised_mean:.2f}")
    print(f"Actual Sample Mean: KES {revenue.mean():.2f}")
    print(f"T-statistic: {t_statistic:.4f}")
    print(f"P-value: {p_value:.4f}")

    if p_value < alpha:
        print("\nDecision: Reject the null hypothesis.")
        print("The average revenue is significantly different from KES 25,000.")

    else:
        print("\nFail to reject the null hypothesis.")
        print("There is insufficient evidence that average revenue differs from KES 25,000.")

    print("\nHypothesis testing completed!")

    return t_statistic, p_value

def compare_sales_channel(df):

    print("\nCOMPARING SALES CHANNEL...")

    #separating revenue by sales channel
    in_store = df[df["sales_channel"] == "In-store"]["revenue"]
    online = df[df["sales_channel"] == "Online"]["revenue"]

    # calculate average revenue
    in_store_mean = in_store.mean()
    online_mean = online.mean()

    # perfoming Welch's Independent samples t-test
    t_statistic, p_value = stats.ttest_ind(
        in_store,
        online,
        equal_var = False
    )

    alpha = 0.5

    print("\nSALES CHANNEL COMPARISON:")
    print(f"In-store Average Revenue: KES {in_store_mean:.2f}")
    print(f"Online Average Revenue: KES {online_mean:.2f}")

    print(f"T-statistics: {t_statistic:.4f}")
    print(f"P-value: {p_value:.4f}")

    if p_value < alpha:
        print("\nThere is a statistically significant difference.")
    else: 
        print("\n There is no statistically significant deifference.")

    print("\nSales channel comparison completed!")
    return t_statistic, p_value

def compare_county_revenue(df):
    print("\nCOMPARING REVENUE ACROSS COUNTIES...")

    #get the unique counties
    counties = df["county"].unique()

    # store revenue for each county
    county_groups = []

    for county in counties:
        revenue = df[df["county"] == county]["revenue"]
        county_groups.append(revenue)
        print(f"{county} Average Revene: KES {revenue.mean():.2f}")

    # perfom one-way ANOVA
    f_statistic, p_value = stats.f_oneway(*county_groups)

    alpha = 0.5

    print("\nANOVA RESULTS:")
    print(f"F-statistic: {f_statistic:.4f}")
    print(f"P-value: {p_value:.4f}")

    if p_value < alpha:
        print("\n Reject the null hypothesis.")
        print("At least one county has a significantly different average revenue.")
    else:
        print("\n Fail to reject the null hypothesis.")
        print("There's insufficient evidence of differences in average revenue.")

    print("County comparison completed!")
    return f_statistic, p_value

def generate_statistical_report(df):

    print("\nGENERATING STATISTICAL REPORT...")

    # --------------------------------
    # 1. DESCRIPTIVE STATISTICS
    # --------------------------------

    mean_revenue = df["revenue"].mean()
    median_revenue = df["revenue"].median()
    mean_profit = df["profit"].mean()
    std_revenue = df["revenue"].std()

    # --------------------------------
    # 2. REVENUE DISTRIBUTION
    # --------------------------------

    skewness = df["revenue"].skew()

    coefficient_variation = (
        std_revenue / mean_revenue
    ) * 100

    q1 = df["revenue"].quantile(0.25)
    q3 = df["revenue"].quantile(0.75)
    iqr = q3 - q1

    # --------------------------------
    # 3. CONFIDENCE INTERVAL
    # --------------------------------

    sample_size = len(df)

    standard_error = std_revenue / np.sqrt(sample_size)

    t_critical = stats.t.ppf(
        0.975,
        df=sample_size - 1
    )

    margin_error = t_critical * standard_error

    lower_limit = mean_revenue - margin_error
    upper_limit = mean_revenue + margin_error

    # --------------------------------
    # 4. HYPOTHESIS TESTING
    # --------------------------------

    t_stat, p_value = stats.ttest_1samp(
        df["revenue"],
        popmean=25000
    )

    if p_value < 0.05:
        hypothesis_decision = "Reject the null hypothesis."
    else:
        hypothesis_decision = "Fail to reject the null hypothesis."

    # --------------------------------
    # 5. SALES CHANNEL COMPARISON
    # --------------------------------

    in_store = df[
        df["sales_channel"] == "In-store"
    ]["revenue"]

    online = df[
        df["sales_channel"] == "Online"
    ]["revenue"]

    channel_t, channel_p = stats.ttest_ind(
        in_store,
        online,
        equal_var=False
    )

    # --------------------------------
    # 6. COUNTY COMPARISON
    # --------------------------------

    county_groups = [
        group["revenue"].values
        for name, group in df.groupby("county")
    ]

    f_stat, anova_p = stats.f_oneway(
        *county_groups
    )

    county_averages = df.groupby("county")["revenue"].mean()

    highest_county = county_averages.idxmax()
    lowest_county = county_averages.idxmin()

    # --------------------------------
    # 7. GENERATE REPORT
    # --------------------------------

    report = f"""
# KENYA DATA INTELLIGENCE SYSTEM

## STATISTICAL ANALYSIS REPORT

### 1. Project Overview

This report presents the statistical analysis
of a synthetic Kenyan sales transaction dataset.

The dataset contains {sample_size:,} transactions.

The analysis investigates revenue, profit,
sales distribution, and differences between
sales groups.

### 2. Descriptive Statistics

| Measurement | Result |
|---|---:|
| Mean Revenue | KES {mean_revenue:,.2f} |
| Median Revenue | KES {median_revenue:,.2f} |
| Mean Profit | KES {mean_profit:,.2f} |
| Revenue Standard Deviation | KES {std_revenue:,.2f} |

Interpretation:
The average transaction revenue was
KES {mean_revenue:,.2f}.

The average transaction profit was
KES {mean_profit:,.2f}.

### 3. Revenue Distribution

| Measurement | Result |
|---|---:|
| First Quartile | KES {q1:,.2f} |
| Third Quartile | KES {q3:,.2f} |
| Interquartile Range | KES {iqr:,.2f} |
| Skewness | {skewness:.4f} |
| Coefficient of Variation | {coefficient_variation:.2f}% |

Interpretation:

The coefficient of variation measures
relative variability in transaction revenue.

The skewness value describes the shape
of the revenue distribution.

### 4. Confidence Interval

The calculated 95% confidence interval
for average transaction revenue is:

- Lower limit: KES {lower_limit:,.2f}
- Upper limit: KES {upper_limit:,.2f}

Interpretation:

The interval provides a range of plausible
values for the population mean revenue,
based on our sample.

### 5. Hypothesis Testing

The hypothesized average revenue was
KES 25,000.

| Measurement | Result |
|---|---:|
| T-statistic | {t_stat:.4f} |
| P-value | {p_value:.4f} |
| Significance Level | 0.05 |

Decision: {hypothesis_decision}

### 6. Sales Channel Comparison

| Sales Channel | Average Revenue |
|---|---:|
| In-store | KES {in_store.mean():,.2f} |
| Online | KES {online.mean():,.2f} |

| Measurement | Result |
|---|---:|
| T-statistic | {channel_t:.4f} |
| P-value | {channel_p:.4f} |

Interpretation:

{"There is a statistically significant difference between the two sales channels." if channel_p < 0.05 else "There is insufficient statistical evidence of a difference in average revenue between the two sales channels."}

### 7. County Revenue Comparison

| County | Average Revenue |
|---|---:|
{chr(10).join(f"| {county} | KES {average:,.2f} |" for county, average in county_averages.items())}

The highest average revenue was recorded
in {highest_county}.

The lowest average revenue was recorded
in {lowest_county}.

ANOVA results:

| Measurement | Result |
|---|---:|
| F-statistic | {f_stat:.4f} |
| P-value | {anova_p:.4f} |
| Significance Level | 0.05 |

Decision: {"Reject the null hypothesis." if anova_p < 0.05 else "Fail to reject the null hypothesis."}

Interpretation:

{"There is evidence that at least one county has a different average revenue." if anova_p < 0.05 else "There is insufficient statistical evidence that average revenue differs across the counties."}

### 8. Overall Conclusion

The statistical analysis examined transaction
revenue, profitability, variability, and differences
between sales groups.

The results provide insights into the behaviour
of the synthetic sales dataset.

These findings demonstrate how statistical
methods can support data-driven business decisions.

Important: This is a synthetic dataset.
The findings should not be interpreted as actual
Kenyan market statistics.

---

END OF REPORT
"""

    # Create reports directory
    Path("reports").mkdir(exist_ok=True)

    # Save the report
    with open(
        "reports/statistical_analysis_report.md",
        "w",
        encoding="utf-8"
    ) as file:

        file.write(report)

    print("\nStatistical report generated successfully!")
    print("Location: reports/statistical_analysis_report.md")

    return report

