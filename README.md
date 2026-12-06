#  🇰🇪 Kenya Data Intelligence System

An end-to-end data science project focused on sales analytics, revenue prediction and machine learning using Python.

## 📌 Project Overview

The Kenya Data Itelligence System is an interactive analytics platform built to explore sales data, identify business insights, evaluate machine learning models and predict revenue.
The project uses a synthetic Kenyan retail sales dataset.

## 🎯 Project Objectives

- Generate and validate sales data.
- Clean and preprocess datasets.
- Perfom exploratory data analysis.
- Conduct statistical analysis.
- Train and evaluate machine learning models.
- Predict sales revenue.
- Visualize results though an interactive dashboard.

## 🛠️  Techonologies used

- Python
- Pandas
- Numpy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Joblib

## 🤖 Machine Learning

Three models were evaluated:
- Linear Regression
- Decision Tree
- Random Forest

Random Forest achieved the strongest overall perfomance in the experimental dataset.

## 📊 Interactive Dashboard

The Streamlit dashboard provides:
- Revenue prediction history
- Interactive date and revenue filters
- Model perfomance comparisons
- Feature importance visualizations
- CSV export functionality

### Dashboard Overview

![Dashboard Overview](screenshots/dashboard_overview.png)

### Revenue Analytics

![Revenue Analytics](screenshots/revenue_analytics.png)

### Model Perfomance

![Model Perfomance1](screenshots/model_perfomance1.png)
![Model Perfomance2](screenshots/model_perfomance2.png)

## 🚀 Running the Dashboard

Install the required packages:

```bash
pip install -r requirements.txt
```
Run the dashboard:

```bash
python -m streamlit run dashboard.py
```

## 📁 Project Structure
```text
Kenya_Data_Intelligence_System/
|
|----data/
|----models/
|----reports/
|----src/
|----main.py
|----predict_revenue.py
|----analyze_predictions.py
|----dashboard.py
|----run_machine_learning.py
|----requirements.txt
|----README.md
```

##  👨‍💻 Author

Data Science and Applied Statistics Student

## 📌 Project Status

Completed core development. Preparing for portfolio presentation.