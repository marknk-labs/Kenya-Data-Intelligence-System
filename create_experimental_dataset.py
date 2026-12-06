import pandas as pd
import numpy as np

#loading our cleaned dataset
df = pd.read_csv(
    "data/processed/kenya_sales_2025_cleaned.csv"
)

# creating a random number generator
rng = np.random.default_rng(42)

#introduving 5% random variation into reevenue
noise = rng.normal(
    loc = 0,
    scale = df["revenue"].abs()*0.05
)

#create a new experimental revenue column
df["revenue"] = df["revenue"]+ noise

# ensure revenue doesn't become negative
df["revenue"] = df["revenue"].clip(lower=0)

#saving the experimental dataset
df.to_csv(
    "data/processed/kenya_sales_2025_experimental.csv",
    index=False
)

print("Experimental dataset created successfully!")

print("\nOriginal revenue statistics:")
print(pd.read_csv(
    "data/processed/kenya_sales_2025_cleaned.csv"
)["revenue"].describe())

print("\nExperimental revenue statistics:")
print(df["revenue"].describe())

