import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def plot_county_revenue(df):
    print("\nCreating County Revenue Chart...")

    #calculate total revenue for each county
    county_revenue = (
        df.groupby("county")["revenue"]
        .sum()
        .sort_values(ascending= False)
        .reset_index()
    )

    #set chart size
    plt.figure(figsize=(10,6))

    #create the bar chart
    sns.barplot(
        data= county_revenue,
        x = "county",
        y = "revenue",
        color= "steelblue"
    )

    #adding chart titles and labels
    plt.title("Total Revenue by County", fontsize = 16)
    plt.xlabel("County", fontsize = 12)
    plt.ylabel("Total Revenue", fontsize = 12)

    #rotate county names
    plt.xticks(rotation = 30)

    #adjust spacing
    plt.tight_layout()

    # save chart
    plt.savefig("reports/county_revenue.png", dpi = 300)

    #displaying chart...
    plt.show()

    print("County revenue chart created successfully!")

def plot_product_perfomance(df):
    print("\nCreating Product Perfomance Chart...")

    product_data = df.groupby("product_name").agg(
        units_sold = ("quantity", "sum"),
        total_revenue = ("revenue", "sum"),
        total_profit = ("profit", "sum")
    ).reset_index()

    product_data = product_data.sort_values(
        by = "total_revenue",
        ascending = False
    )

    # Display the perfomance table
    print("\nProduct Perfomance Salary:")
    print(product_data.round(2))

    #prepare data for plotting
    chart_data = product_data.melt(
        id_vars = "product_name",
        value_vars = ["total_revenue", "total_profit"],
        var_name = "metric",
        value_name = "amount"
    )

    # creating the chart
    plt.figure(figsize=(12,7))

    sns.barplot(
        data = chart_data,
        y = "product_name",
        x = "amount",
        hue = "metric"
    )

    #customizing the chart
    plt.title("Product Revenue and Profit Perfomance", fontsize = 16)
    plt.xlabel("Amount (KES)", fontsize = 12)
    plt.ylabel("Product", fontsize = 12)

    plt.legend(title= "Perfomance Metric")
    plt.tight_layout()

    #saving the chart
    plt.savefig(
        "reports/product_perfomance.png",
        dpi=300
    )

    plt.show()

    print("Product perfomance chart created successfully!")
    return product_data

def plot_monthly_revenue(df):
    print("\nCreating Monthly Revenue Trend Chart...")

    # convert date column into datetime format
    df["date"] = pd.to_datetime(df["date"])

    #grouping revenue by month
    monthly_revenue = df.groupby(
        df["date"].dt.to_period("M")
    )["revenue"].sum().reset_index()

    #converting month back to timestamp
    monthly_revenue["date"] = monthly_revenue["date"].astype(str)

    #creating the chart
    plt.figure(figsize=(12,6))

    sns.lineplot(
        data = monthly_revenue,
        x = "date",
        y = "revenue",
        marker = "o",
        linewidth = 2
    )

    plt.title("Monthly Revenue Trends - 2025", fontsize = 16)
    plt.xlabel("Month", fontsize = 12)
    plt.ylabel("Total Revenue (KES)", fontsize = 12)
    plt.xticks(rotation = 45)

    plt.tight_layout()

    plt.savefig("reports/monthly_revenue_trend.png", dpi = 300)
    plt.show()
    print("Monthly revenue trend chart created successfully!")

    return monthly_revenue

def plot_payment_distribution(df):
    print("\nCreating Payment Method Distribution Chart...")

    #counting transactions for each payment method
    payment_data = df["payment_method"].value_counts().reset_index()

    payment_data.columns = ["payment_method", "transactions"]

    print("\nPayment Method Summary:")
    print(payment_data)

    #creating the pie chart
    plt.figure(figsize=(8,8))

    plt.pie(
        payment_data["transactions"],
        labels = payment_data["payment_method"],
        autopct="%1.1f%%",
        startangle= 90
    )

    plt.title("Payment Method Distribution", fontsize = 16)
    plt.tight_layout()

    plt.savefig("reports/payment_method_distribution.png", dpi = 300)
    plt.show()

    print("\nPayment distribution chart created successfully!")
    return payment_data

def plot_sales_channel_comparison(df):
    print("\nCreating Sales Channel Comparison Chart...")

    #calculating revenue and profits by sales channel
    channel_data = df.groupby("sales_channel").agg(
        total_revenue = ("revenue", "sum"),
        total_profit = ("profit", "sum"),
        total_transactions = ("transaction_id", "count")
    ).reset_index()

    #Displaying summary
    print("\nSales Channel Perfomance:")
    print(channel_data.round(2))

    #converting data for visualization
    chart_data = channel_data.melt(
        id_vars = "sales_channel",
        value_vars = ["total_revenue", "total_profit"],
        var_name = "metric",
        value_name = "amount"
    )

    plt.figure(figsize=(10,6))

    sns.barplot(
        data = chart_data,
        x= "sales_channel",
        y = "amount",
        hue = "metric"
    )

    plt.title("Sales Channel Revenue and Profit Comparison", fontsize = 16)
    plt.xlabel("Sales Channel", fontsize = 12)
    plt.ylabel("Amount (KES)", fontsize = 12)
    plt.legend(title="Perfomance Metric")

    plt.tight_layout()

    plt.savefig("reports/sales_channel_comparison.png", dpi = 300)

    plt.show()

    print("\nSales Channel comparison chart created successfully!")
    return channel_data

def plot_correlation_heatmap(df):
    print("\nCreating Correlation Heatmap...")

    # select numerical columns
    numerical_data = df[
        ["quantity", "revenue","profit", "discount_pct"]
    ]

    #calculating correlations
    correlation_matrix = numerical_data.corr()

    print("\nCorrelation Matrix:")
    print(correlation_matrix.round(2))

    plt.figure(figsize=(9,7))

    sns.heatmap(
        correlation_matrix,
        annot= True,
        cmap = "coolwarm",
        fmt = ".2f",
        linewidths = 0.5
    )

    plt.title("Sales Data Correlation Heatmap", fontsize = 16)
    plt.tight_layout

    plt.savefig("reports/correlation_heatmap.png", dpi = 300)
    plt.show()

    print("Correlation heatmap created successfully!")
    return correlation_matrix