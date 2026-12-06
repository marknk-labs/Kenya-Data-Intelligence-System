
from pathlib import Path

from src.data_generator import SalesDataGenerator
from src.data_validator import validate_sales_data

def main():

    print("=" * 60)
    print("       KENYA DATA INTELLIGENCE SYSTEM")
    print("=" * 60)

    # Step 1: Initialize the generator
    print("\n[1] Initializing data generator...")

    generator = SalesDataGenerator(
        num_transactions=5000,
        seed=42
    )

    # Step 2: Generate sales data
    print("\n[2] Generating sales transactions...")

    df = generator.generate_transactions()

    print(f"Generated {len(df):,} transactions.")

    # Step 3: Validate the dataset
    print("\n[3] Validating dataset...")

    errors = validate_sales_data(df)

    if errors:
        print("\nValidation failed!")

        for error in errors:
            print(f" - {error}")

        return

    print("Dataset validation successful!")

    # Step 4: Create output directory
    output_directory = Path("data/raw")

    output_directory.mkdir(
        parents=True,
        exist_ok=True
    )

    # Step 5: Export dataset
    output_file = output_directory / "kenya_sales_2025.csv"

    df.to_csv(output_file, index=False)

    print(f"\n[4] Dataset saved to: {output_file}")

    # Step 6: Display dataset information
    print("\n[5] DATASET OVERVIEW")

    print("-" * 60)

    print(f"Total transactions: {len(df):,}")

    print(f"Total counties: {df['county'].nunique()}")

    print(f"Total branches: {df['branch'].nunique()}")

    print(f"Total products: {df['product_id'].nunique()}")

    print(f"Total revenue: KSh {df['revenue'].sum():,.2f}")

    print(f"Average revenue: Ksh {df['revenue'].mean():,.2f}")

    print(f"Total profit: KSh {df['profit'].sum():,.2f}")

    print("\n[6] FIRST FIVE TRANSACTIONS")

    print(df.head())

    print("\n[7] DATASET STRUCTURE")

    print(df.info())

    print("\n" + "=" * 60)
    print("       PART 1 COMPLETED SUCCESSFULLY!")
    print("=" * 60)

if __name__ == "__main__":
    main()