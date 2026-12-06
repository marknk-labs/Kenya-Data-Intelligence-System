import streamlit as st
import pandas as pd

#page configuration
st.set_page_config(
    page_title= "Kenya Data Intelligence System",
    page_icon="📊",
    layout = "wide"
)

# Dashboard header
st.title("🇰🇪 Kenya Data Intelligence System")
st.markdown(
    """
    ### Sales Ananlytics & Machine Learning Platform
    Monitor revenue predictions, evaluate machine learning models and explore transaction performance.
    """
)

st.divider()

#loading prediction history
df = pd.read_csv("reports/prediction_history.csv")

# preparing prediction dates
df["prediction_date"] = pd.to_datetime(
    df["prediction_date"],
    format = "mixed",
    errors = "coerce"
)

#RESET FILTERS 
def reset_filters():
    st.session_state["date_filter"] = (
        start_date,
        end_date
    )

    st.session_state["revenue_filter"] = (
        min_revenue,
        max_revenue
    )

st.sidebar.title("📊KDIs")
st.sidebar.caption("Kenya Data Intelligence System")

st.sidebar.markdown("---")
st.sidebar.subheader("About this project")
st.sidebar.write(
    "An interactive sales analytics platform " \
    "powered by Python and Machine Learning."
)
st.sidebar.markdown("---")


#date filter
st.sidebar.header("Dashboard Filters")

valid_dates = df["prediction_date"].dropna()
if not valid_dates.empty:
    start_date = valid_dates.min().date()
    end_date = valid_dates.max().date()

    selected_dates = st.sidebar.date_input(
        "Select prediction period",
        value = (start_date, end_date),
        min_value = start_date,
        max_value = end_date,
        key = "date_filter"
    )

    if len(selected_dates) == 2:
        start, end = selected_dates
        df = df[
            df["prediction_date"].dt.date.between(
                start, end
            )
        ]

st.sidebar.button(
    "Reset Filters",
    on_click= reset_filters
)

# Revenue range filter
st.sidebar.subheader("Revenue Filter")

min_revenue = float(df["predicted_revenue"].min())
max_revenue = float(df["predicted_revenue"].max())

if min_revenue < max_revenue:
    revenue_range = st.sidebar.slider(
        "Select predicted revenue range(KES)",
        min_value = min_revenue,
        max_value = max_revenue,
        value = (min_revenue, max_revenue),
        key = "revenue_filter"
    )

    df = df[
        df["predicted_revenue"].between(
            revenue_range[0],
            revenue_range[1]
        )
    ]

#loading model comparison results
model_results = pd.read_csv(
    "reports/model_comparison.csv"
)

# loading feature importance data
feature_importance = pd.read_csv(
    'reports/feature_importance.csv'
)

# Filtered data summary
st.sidebar.divider()
st.sidebar.subheader("Filtered Data Summary")
st.sidebar.metric(
    "Transactions",
    len(df)
)

if not df.empty:
    st.sidebar.metric(
        "Average Revenue",
        f"KES {df["predicted_revenue"].mean():,.2f}"
    )

    st.sidebar.metric(
        "Total Revenue",
        f"KES {df['predicted_revenue'].sum():,.2f}"
    )

else:
    st.sidebar.warning(
        "No transactions match the selected filters."
    )

#dataset overview
st.header("Business Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Total Predictions",
        len(df)
    )

with col2:
    st.metric(
        "Average Predicted Revenue",
        f"KES {df['predicted_revenue'].mean():,.2f}"
    )

with col3:
    st.metric(
        "Highest Predicted Revenue",
        f"KES {df['predicted_revenue'].max():,.2f}"
    )
st.divider()

# display prediction history
st.header("Prediction History")
if not df.empty:
    st.dataframe(df, use_container_width = True)
else:
    st.info("No prediction records match the selected filters.")


# Download filtered data
st.subheader("Export Filtered Transactions")

csv_data = df.to_csv(index=False).encode("utf-8")

st.download_button(
    label = "Download Prediction History CSV",
    data = csv_data,
    file_name = "filtered_prediction_history.csv",
    mime = "text/csv"
)

#revenue visualization
st.header("Revenue Analytics")
st.subheader("Predicted Revenue per Transaction")
st.caption(
    "This chart compares predicted revenue across " \
    "individual transactions."
)

if not df.empty:
    st.bar_chart(df["predicted_revenue"])
else:
    st.info("No revenue data available for the selected filters.")

st.divider()

# predicted vs actual revenue
accuracy_df = df.dropna(
    subset= ["actual_revenue"]
)

if not accuracy_df.empty:
    st.subheader("Predicted vs Actual Revenue")
    st.caption(
        "Compares the model's predicted revenue against the actual revenue entered for each transaction."
    )
    comparison = accuracy_df[
        ["predicted_revenue", "actual_revenue"]
    ]
    st.bar_chart(comparison)

else:
    st.info("No actual records available yet.")

# model perfomance analysis
st.header("Model Perfomance")
st.subheader("Model Comparison")
st.dataframe(
    model_results,
    use_container_width= True
)

st.subheader("Model R-squared Comparison")
r2_chart = model_results.set_index("Model")["R-squared"]
st.bar_chart(r2_chart)
st.divider()

#feature importance analysis
st.header("Feature Importance")

st.write(
    "This chart shows the relative contribution of each"
    "feature to the Random Forest model's predictions."
)

st.bar_chart(
    feature_importance.set_index("Feature")["Importance"]
)

st.subheader("Feature Importance Details")

st.dataframe(
    feature_importance,
    use_container_width= True
)
st.divider()

# PREDICTION ACCURACY ANALYSIS
st.header("Prediction Accuracy")

accuracy_df = df.dropna(
    subset = ["actual_revenue"]
).copy()

if not accuracy_df.empty:
    accuracy_df["absolute_error"]=(
        accuracy_df["predicted_revenue"]
        - accuracy_df["actual_revenue"]
    ).abs()

    accuracy_df["percentage_error"] = (
        accuracy_df["absolute_error"]
        /accuracy_df["actual_revenue"].abs()
    )* 100

    mae = accuracy_df["absolute_error"].mean()

    average_percentage_error = (
        accuracy_df["percentage_error"].mean()
    )

    # preparing accuracy trend data
    accuracy_df["prediction_date"] = pd.to_datetime(
        accuracy_df["prediction_date"],
        errors = "coerce"
    )

    accuracy_df = accuracy_df.dropna(
        subset=["prediction_date"]
    ).sort_values("prediction_date")

    accuracy_df["cumulative_mae"] = (
        accuracy_df["absolute_error"].expanding().mean()
    )

    best_error = accuracy_df["absolute_error"].min()
    worst_error = accuracy_df["absolute_error"].max()

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Mean Absolute Error", f'KES{mae:,.2f}')

    col2.metric(
        "Average Percentage Error",
        f"{average_percentage_error:.2f}%"
    )

    col3.metric("Best Prediction Error", f'KES {best_error:,.2f}')
    col4.metric("Worst Prediction Error", f'KES {worst_error:,.2f}')

else:
    st.info("No actual revenue records available yet.")
st.divider()

# predicted vs actual revenue
if not accuracy_df.empty:
    st.subheader("Predicted vs Actual Revenue")

    comparison = accuracy_df [
        ["predicted_revenue", "actual_revenue"]
    ]

    st.bar_chart(comparison)

if not accuracy_df.empty:
    st.subheader("Prediction Accuracy Over Time")
    st.caption(
        "Tracks how the model's Mean Absolute Error (MAE) changes as more actual revenue records are added. " \
        "Lower MAE indicates better prediction accuracy."
    )

    trend_df = accuracy_df.set_index("prediction_date")

    st.line_chart(
        trend_df["cumulative_mae"]
    )

st.divider()
st.markdown(
    """
    <div style = "text-align: center;">
    <p><b>Kenya Data Intelligence System</b></p>
    <p>Built with Python, Pandas, Scikit-learn and Streamlit</p>
    <p>Data Science and Applied Statistics Portfolio Project</p>
    </div>
    """,
    unsafe_allow_html = True
)
