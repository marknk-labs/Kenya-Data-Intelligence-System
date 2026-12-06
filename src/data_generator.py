
import numpy as np
import pandas as pd

class SalesDataGenerator:
    """
    Generates synthetic supermarket sales data
    for the Kenya Data Intelligence System.
    """

    def __init__(self, num_transactions=5000, seed=42):

        self.num_transactions = num_transactions
        self.rng = np.random.default_rng(seed)

        # Kenyan counties and their supermarket branches
        self.branches = {
            "Nairobi": ["Westlands", "CBD", "Karen"],
            "Kiambu": ["Thika", "Ruiru", "Kiambu Town"],
            "Nakuru": ["Nakuru Town", "Naivasha"],
            "Mombasa": ["Nyali", "Likoni"],
            "Kisumu": ["Kisumu CBD", "Milimani"],
            "Machakos": ["Machakos Town", "Athi River"],
            "Eldoret": ["Eldoret CBD", "Langas"]
        }

        # Product catalogue
        self.products = [
            {
                "product_id": "P001",
                "product_name": "Rice 2kg",
                "category": "Groceries",
                "unit_price": 350,
                "unit_cost": 280
            },
            {
                "product_id": "P002",
                "product_name": "Cooking Oil 1L",
                "category": "Groceries",
                "unit_price": 280,
                "unit_cost": 220
            },
            {
                "product_id": "P003",
                "product_name": "Sugar 2kg",
                "category": "Groceries",
                "unit_price": 320,
                "unit_cost": 260
            },
            {
                "product_id": "P004",
                "product_name": "Laptop",
                "category": "Electronics",
                "unit_price": 65000,
                "unit_cost": 55000
            },
            {
                "product_id": "P005",
                "product_name": "Smartphone",
                "category": "Electronics",
                "unit_price": 25000,
                "unit_cost": 21000
            },
            {
                "product_id": "P006",
                "product_name": "T-Shirt",
                "category": "Clothing",
                "unit_price": 1200,
                "unit_cost": 750
            },
            {
                "product_id": "P007",
                "product_name": "Jeans",
                "category": "Clothing",
                "unit_price": 2500,
                "unit_cost": 1700
            },
            {
                "product_id": "P008",
                "product_name": "Detergent",
                "category": "Household",
                "unit_price": 450,
                "unit_cost": 320
            },
            {
                "product_id": "P009",
                "product_name": "Electric Kettle",
                "category": "Household",
                "unit_price": 2800,
                "unit_cost": 2100
            },
            {
                "product_id": "P010",
                "product_name": "Body Lotion",
                "category": "Personal Care",
                "unit_price": 650,
                "unit_cost": 420
            },
            {
                "product_id": "P011",
                "product_name": "Wireless Mouse",
                "category": "Electronics",
                "unit_price": "1500",
                "unit_cost": "950"
            }
        ]

        self.payment_methods = [
            "M-Pesa",
            "Cash",
            "Card",
            "Bank Transfer"
        ]

        self.customer_types = [
            "Regular",
            "New",
            "Loyal"
        ]

        self.sales_channels = [
            "In-store",
            "Online"
        ]

    def generate_transactions(self):

        # Generate transaction dates throughout 2025
        start_date = pd.Timestamp("2025-01-01")

        random_days = self.rng.integers(
            0, 365, size=self.num_transactions
        )

        transaction_dates = (
            start_date + pd.to_timedelta(random_days, unit="D")
        )

        # Generate unique transaction IDs
        transaction_ids = [
            f"TXN-{i:06d}"
            for i in range(1, self.num_transactions + 1)
        ]

        # Randomly select counties
        counties = list(self.branches.keys())

        selected_counties = self.rng.choice(
            counties,
            size=self.num_transactions
        )

        # Select a branch belonging to each county
        selected_branches = [
            self.rng.choice(self.branches[county])
            for county in selected_counties
        ]

        # Select products
        product_indices = self.rng.integers(
            0,
            len(self.products),
            size=self.num_transactions
        )

        selected_products = [
            self.products[index]
            for index in product_indices
        ]

        # Extract product information
        product_ids = [
            product["product_id"]
            for product in selected_products
        ]

        product_names = [
            product["product_name"]
            for product in selected_products
        ]

        categories = [
            product["category"]
            for product in selected_products
        ]

        unit_prices = np.array([
            product["unit_price"]
            for product in selected_products],
            dtype = float
            )

        unit_costs = np.array([
            product["unit_cost"]
            for product in selected_products],
            dtype = float
            )
        print("Unit prices:", unit_prices.dtype)
        print("Unit costs:", unit_costs.dtype)

        # Generate quantities sold
        quantities = self.rng.poisson(
            lam=2,
            size=self.num_transactions
        ) + 1

        quantities = np.clip(quantities, 1, 15)

        # Generate discounts
        discount_percentages = self.rng.choice(
            [0, 0.05, 0.10, 0.15],
            size=self.num_transactions,
            p=[0.50, 0.25, 0.15, 0.10]
        )

        # Generate payment methods
        payment_methods = self.rng.choice(
            self.payment_methods,
            size=self.num_transactions,
            p=[0.55, 0.20, 0.20, 0.05]
        )

        # Generate customer types
        customer_types = self.rng.choice(
            self.customer_types,
            size=self.num_transactions,
            p=[0.45, 0.25, 0.30]
        )

        # Generate sales channels
        sales_channels = self.rng.choice(
            self.sales_channels,
            size=self.num_transactions,
            p=[0.80, 0.20]
        )

        # Calculate financial values
        gross_sales = unit_prices * quantities

        discount_amounts = (
            gross_sales * discount_percentages
        )

        revenue = gross_sales - discount_amounts

        total_cost = unit_costs * quantities

        profit = revenue - total_cost

        # Construct the final dataset
        sales_data = {
            "transaction_id": transaction_ids,
            "date": transaction_dates,
            "county": selected_counties,
            "branch": selected_branches,
            "product_id": product_ids,
            "product_name": product_names,
            "category": categories,
            "unit_price": unit_prices,
            "unit_cost": unit_costs,
            "quantity": quantities,
            "discount_pct": discount_percentages,
            "payment_method": payment_methods,
            "customer_type": customer_types,
            "sales_channel": sales_channels,
            "gross_sales": gross_sales,
            "discount_amount": discount_amounts,
            "revenue": revenue,
            "total_cost": total_cost,
            "profit": profit
        }

        # Convert dictionary into a Pandas DataFrame
        df = pd.DataFrame(sales_data)

        # Round financial columns to two decimal places
        financial_columns = [
            "gross_sales",
            "discount_amount",
            "revenue",
            "total_cost",
            "profit"
        ]

        df[financial_columns] = df[financial_columns].round(2)

        return df