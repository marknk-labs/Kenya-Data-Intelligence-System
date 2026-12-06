import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("reports/prediction_history.csv")

print("\nPREDICTION HISTORY")
print(df)

print("\nPREDICTION SUMMARY")

print("Total Predictions: ", len(df))
print("Average predicted revenue:",
    df["predicted_revenue"].mean())

print("Highest predicted revenue:",
    df["predicted_revenue"].max())

print("Lowest predicted revenue:",
    df["predicted_revenue"].min())

print("Total predicted revenue:",
    df["predicted_revenue"].sum())

plt.figure(figsize= (9, 5))
plt.bar(
    range(1, len(df) + 1),
    df["predicted_revenue"]
)

plt.xlabel("Transaction Number")
plt.ylabel("Predicted Revenue (KES)")
plt.title("Predicted Revenue by Transaction")

plt.xticks(range(1, len(df)+1))

for bar in plt.gca().patches:
    plt.text(
        bar.get_x() + bar.get_width() /2,
        bar.get_height(),
        f'KES {bar.get_height():,.0f}',
        ha = 'center',
        va = 'bottom'
    )
plt.tight_layout()
plt.savefig(
    "reports/predicted_revenue_by_transaction.png",
    dpi = 300
)

plt.show()
print("\nPrediction revenue graph saved successfully!")

# prediction accuracy analysis
print("\nPREDICTION ACCURACY ANALYSIS")

# Keep only transactions with actual revenue recorded
accuracy_df = df.dropna(subset = ["actual_revenue"]).copy()

if not accuracy_df.empty:
    #calcuating predictions errors
    accuracy_df["error"] = (
        accuracy_df["predicted_revenue"]
        - accuracy_df["actual_revenue"]
    )

    accuracy_df["absolute_error"] = accuracy_df["error"].abs()

    #sorting transactions by prediction date
    accuracy_df["prediction_date"] = pd.to_datetime(
    accuracy_df["prediction_date"].str.replace(" ", "", regex=False),
    format="%Y-%m-%d %H:%M:%S",
    errors="coerce"
    )

    accuracy_df = accuracy_df.sort_values(
        by = "prediction_date"
    )
    #calculate cumulative average prediction error
    accuracy_df["cumulative_mae"] = (
        accuracy_df["absolute_error"].expanding().mean()
    )

    accuracy_df["percentage_error"] = (
        accuracy_df["absolute_error"]
        / accuracy_df["actual_revenue"].abs()
    ) * 100

    #display results
    print("\nINDIVIDUAL PREDICTION ERRORS")
    print(accuracy_df[
        ["predicted_revenue", "actual_revenue", "absolute_error", "percentage_error"]
    ])

    # calculating overall MAE
    mae = accuracy_df["absolute_error"].mean()

    print("\nOVERALL ACCURACY RESULTS")
    print(f"Mean Absolute Error: KES {mae:,.2f}")

    print(
        f"Average Percentage Error: "
        f"{accuracy_df['percentage_error'].mean():.2f}%"
    ) 

else:
    print("No actual revenue records available yet.")

# predicted vs actual revenue visualization
if not accuracy_df.empty:
    plt.figure(figsize = (10,6))
    transactions = range(1, len(accuracy_df) + 1)

    width = 0.35
    plt.bar(
        [x - width/2 for x in transactions],
        width,
        label = "Predicted Revenue"
    )

    plt.bar(
        [x + width/2 for x in transactions],
        accuracy_df["actual_revenue"],
        width,
        label = "Actual Revenue"
    )

    plt.xlabel("Transaction Number")
    plt.ylabel("Revenue (KES)")
    plt.title("Predicted Revenue vs Actual Revenue")
    plt.xticks(list(transactions))
    plt.legend()
    plt.tight_layout()
    plt.savefig(
        "reports/predicted_vs_actual_revenue.png",
        dpi = 300
    )
    plt.show()
    print("\nPrediction comparison graph saved successfully!")

# prediction accuracy over time
if not accuracy_df.empty:
    plt.figure(figsize=(10,6))
    plt.plot(
        accuracy_df["prediction_date"],
        accuracy_df["cumulative_mae"],
        marker = "o",
        label = "Cumulative MAE"
    )

    plt.xlabel("Prediction Date")
    plt.ylabel("Mean Absolute Error (KES)")
    plt.title("Prediction Accuracy Over Time")
    plt.xticks(rotation = 45)
    plt.legend()
    plt.tight_layout()
    plt.savefig(
        "reports/prediction_accuracy_over_time.png",
        dpi = 300
    )

# prediction perfomance report
print("\nGENERATING PREDICTION PERFOMANCE REPORT...")

#identifying the best and worst conditions
if not accuracy_df.empty:
    best_prediction = accuracy_df.loc[
        accuracy_df["absolute_error"].idxmin()
    ]

    worst_prediction = accuracy_df.loc[
        accuracy_df["absolute_error"].idxmax()
    ]

    report = {
        "total_predictions": len(df),
        "predictions_with_actual_values": len(accuracy_df),
        "mean_absolute_error": accuracy_df["absolute_error"].mean(),
        "average_percentage_error": accuracy_df["percentage_error"].mean(),
        "best_prediction_error": best_prediction["absolute_error"],
        "worst_prediction_error": worst_prediction["absolute_error"]
    }

else:
    report = {
        "total_predictions": len(df),
        "predictions_with_actual_values": 0,
        "mean_absolute_error": None,
        "average_percentage_error": None,
        "best_prediction_error": None,
        "worst_prediction_error": None
    }

#Converting report into a DataFrame
report_df = pd.DataFrame([report])

#saving report
report_df.to_csv(
    "reports/prediction_perfomance_summary.csv",
    index = False
)

print("\nPREDICTION PERFOMANCE REPORT")
print(report_df.to_string(index= False))
print("\nPerfomance report saved successfully!")
