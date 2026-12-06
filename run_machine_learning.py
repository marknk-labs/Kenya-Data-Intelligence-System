import pandas as pd
import os
from src.machine_learning import prepare_ml_data
from src.machine_learning import(
    prepare_ml_data,
    train_linear_regression,
    evaluate_model,
    visualize_predictions
)
from src.machine_learning import analyze_feature_importance
from src.machine_learning import compare_models
from src.machine_learning import perfom_cross_validation
from src.machine_learning import compare_training_testing_perfomance
from src.machine_learning import calculate_feature_importance
from src.machine_learning import visualize_feature_importance 
from src.machine_learning import save_model
from src.machine_learning import load_model

# prepare the dataset
X_train, X_test, y_train, y_test = prepare_ml_data()

# train the model
model = train_linear_regression(X_train, y_train)

# evaluate model
predictions = evaluate_model(model, X_test, y_test)
visualize_predictions(y_test, predictions)
analyze_feature_importance(model, X_train)

#comparing all 3 models
results_df, models = compare_models(X_train, X_test, y_train, y_test)

# saving model comparison results

os.makedirs("reports", exist_ok= True)
results_df.to_csv(
    "reports/model_comparison.csv",
    index = False
)

print("\nModel comparison results saved successfully!")

feature_importance = calculate_feature_importance(
    models["Random Forest"],
    X_train
)

feature_importance.to_csv(
    "reports/feature_importance.csv",
    index = False
)

print("Feature importance data saved successfully!")

save_model(
    models["Random Forest"],
    "random_forest_model.pkl"
)
loaded_model = load_model("random_forest_model.pkl")
new_transaction = pd.DataFrame({
    "unit_price": [1500],
    "quantity": [3],
    "discount_pct": [0.10]
})

prediction = loaded_model.predict(new_transaction)
print(f"\nPredicted Revenue: KES {prediction[0]:,.2f}")
visualize_feature_importance(feature_importance)
perfom_cross_validation(X_train, y_train)
compare_training_testing_perfomance(X_train, X_test, y_train, y_test)
