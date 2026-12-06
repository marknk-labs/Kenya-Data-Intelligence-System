# Kenya Data Intelligence System

## Exploratory Data Analysis(EDA) Report

Project: Kenya Data Intelligence System
Analysis Period: January-December 2025
Dataset: Synthetic Kenya Sales Transactions
Analysis Tools: Python(Pandas, NumPy)

## 1\. Introduction

The purpose of this analysis is to explore sales performance across different counties, branches, products, payment methods, sales channels and months.

The analysis uses a clean synthetic dataset containing Kenyan sales transactions.

## 2\. Key Findings

### 2.1 County Performance

* Mombasa recorded the highest total revenue.
* County performance was compared using revenue, profit and transaction counts.

### 2.2 Product Performance

* Rice 2kg recorded the highest number of units sold.
* product performance was evaluated based on units sold, revenue and profit.

### 2.3 Payment Methods

* M-Pesa was the most popular payment method
* Payment methods were compared using transaction counts and revenue.

### 2.4 Branch Performance

* Likoni recorded the highest total revenue.
* Branches were evaluated based on revenue, profit and transaction volume.

### 2.5 Sales Channel Performance

* In- store sales generated the highest revenue.
* Online and in- store channels were compared using revenue, profit and average transaction revenue.

### 2.6 Monthly Sales Performance

* July 2025 recorded the highest revenue.
* November 2025 recorded the lowest revenue.
* July 2025 also recorded the highest profit.

## 3.Correlation Analysis

The following correlation results were obtained:

|Relationship|Correlation|
|-|-:|
|Quantity vs Revenue|0.20|
|Quantity vs Profit|0.21|
|Revenue vs profit|0.91|
|Discount vs profit|-0.16|
|Discount vs Revenue|-0.02|

### Interpretation

* Revenue and profit have a strong positive relationship(0.91)
* Quantity and revenue have a weak positive relationship(0.20)
* Discount percentage and profit have a weak negative relationship(-0.16)
* Discount percentage and revenue have almost no linear relationship(-0.02)

Correlation indicates association and does not establish causation.

## 4\. Conclusion

The exploratory analysis identified Mombasa as the highest revenue county, Rice 2kg as the highest best-selling product, M-Pesa as the most popular payment method and Likoni as the highest revenue branch.

July 2025 was the strongest month in both revenue and profit, while November 2025 recorded the lowest revenue.

The correlation analysis also revealed a strong positive relationship between revenue and profit.

## 5\. Limitations

* The dataset is synthetically generated and does not represent actual Kenyan business transactions.
* Correlation does not prove causation.
* Further analysis and visualization would help reveal additional patterns.

## 6\. Next Steps

The next phase will focus on data visualization using Matplotlib and Seaborn to communicate the findings through charts and graphs.

