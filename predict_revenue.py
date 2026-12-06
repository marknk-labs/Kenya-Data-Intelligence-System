import pandas as pd
import os
from datetime import datetime
from src.machine_learning import load_model

model = load_model("random_forest_model.pkl")
print("\nKENYA DATA INTELLIGENCE SYSTEM")
print("REVENUE PREDITION")

choice = "yes"
prediction_history = []
while choice.lower() == "yes":
    try:
        print("\n--- NEW TRANSACTION ---")

        unit_price = float(input("Enter unit price (KES): "))
        quantity = int(input("Enter quantity: "))
        discount_pct = float(input("Enter discount percentage (i.e. 10 for 10%): "))
        
        if unit_price <= 0:
            print("Error: Unit price must be greater than zero.")
        elif quantity <= 0:
            print("Error: Quantity must be greater than zero.")
        elif discount_pct <= 0 or discount_pct > 100:
            print("Error: Discount must be between 0 and 100.")
        else:
            discount_pct = discount_pct/100

            new_transaction = pd.DataFrame({
                "unit_price": [unit_price],
                "quantity": [quantity],
                "discount_pct": [discount_pct]
            })

            prediction = model.predict(new_transaction)

            print("\nPREDICTION RESULTS")
            print(f"Estimated Revenue: KES {prediction[0]:,.2f}")

            actual_revenue_input = input(
                "\nEnter actual revenue (or press Enter to skip): "

            )

            if actual_revenue_input.strip():
                actual_revenue = float(actual_revenue_input)
            else:
                actual_revenue = None

            prediction_history.append({
                "unit_price": unit_price,
                "quantity": quantity,
                "discount_pct": discount_pct,
                "predicted_revenue": prediction[0],
                "actual_revenue": actual_revenue,
                "prediction_date": datetime.now().strftime("%Y - %m - %d %H:%M:%S")
            })

    except ValueError:
        print("Invalid input! Please enter numbers only.")
    choice = input("\nDo you want to make another prediction? (yes/no): ")
if prediction_history:
    history_df = pd.DataFrame(prediction_history)

    os.makedirs("reports", exist_ok= True)

    history_file = "reports/prediction_history.csv"

    if os.path.exists(history_file):
        old_history = pd.read_csv(history_file)
        history_df = pd.concat(
            [old_history, history_df],
            ignore_index= True
        )

    history_df.to_csv(
        history_file,
        index = False
    )
    

    print("\nPrediction history saved successfully!")
print("Thank you for using Kenya Data Intelligence System!")