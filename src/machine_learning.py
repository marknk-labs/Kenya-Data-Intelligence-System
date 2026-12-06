import joblib 
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import cross_val_score

def prepare_ml_data():
    print("\nPREPARING MACHINE LEARNING DATA...")

    #loading the cleaned dataset
    df = pd.read_csv(
        "data/processed/kenya_sales_2025_experimental.csv"
    )

    #selecting the features (X)
    X = df[[
        "unit_price",
        "quantity",
        "discount_pct"
    ]]

    #selecting the targets (y)
    y = df["revenue"]

    # split data into training and testing sets
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size= 0.2,
        random_state= 42
    )

    print("\nDATA PREPARATION RESULTS:")
    print(f"Total transactions: {len(df)}")
    print(f"Training records: {len(X_train)}")
    print(f"Testing records: {len(X_test)}")

    print("\nFeatures:")
    print(X.columns.tolist())

    print("\nTarget:")
    print("revenue")

    print("\nMachine learning data prepared successfully!")
    return X_train, X_test, y_train, y_test

def train_linear_regression(X_train, y_train):
    print("\nTRAINING LINEAR REGRESSION MODEL...")

    #creating the model
    model = LinearRegression()

    # training the model using our training data
    model.fit(X_train, y_train)
    print("\nMODEL TRAINING RESULTS:")
    print("Model: Linear Regression")

    print(f"Intercept: {model.intercept_:.2f}")
    print("\nModel Coefficients:")

    for feature, coefficient in zip(
        X_train.columns,
        model.coef_
    ):
        print(f"{feature}: {coefficient:.4f}")
    print("\nModel trained successfully!")

    return model

def evaluate_model(model, X_test, y_test):
    print("\nEVALUATING MACHINE LEARNING MODEL...")

    # generating predictions
    predictions = model.predict(X_test)

    # calculating evaluation metrics
    mae = mean_absolute_error(y_test, predictions)
    mse = mean_squared_error(y_test, predictions)
    rmse = mse ** 0.5
    r2 = r2_score(y_test, predictions)

    print("\nMODEL EVALUATION RESULTS:")
    print(f"MAE: KES {mae:.2f}")
    print(f"MSE: {mse:.2f}")
    print(f"RMSE: KES {rmse:.2f}")
    print(f"R-squared: {r2:.4f}")
    print("\nModel evaluation completed!")
    return predictions

def visualize_predictions(y_test, predictions):
    print("\nGENERATING PREDICTION VISUALIZATION...")

    plt.figure(figsize=(10,6))

    #plot actual vs predicted revenue
    sns.scatterplot(
        x = y_test,
        y = predictions,
        alpha = 0.6
    )

    #perfect prediction reference line
    minimum = min(y_test.min(), predictions.min())
    maximum = max(y_test.max(), predictions.max())

    plt.plot(
        [minimum, maximum],
        [minimum, maximum],
        linestyle = "--"
    )

    plt.xlabel("Actual Revenue (KES)")
    plt.ylabel("Predicted Revenue (KES)")

    plt.title("Actual vs Predicted Revenue")
    plt.tight_layout()

    plt.savefig(
        "reports/actual_vs_predicted_revenue.png"
    )

    plt.show()
    print("\nPrediction visualization saved successfully!")

def analyze_feature_importance(model, X_train):
    print("\nANALYZING FEATURE IMPORTANCE...")

    #getting model coefficients
    importance = pd.DataFrame({
        "Feature": X_train.columns,
        "Coefficient": model.coef_
    })

    #calculating absolute importance
    importance["Importance"] = importance["Coefficient"].abs()

    #sorting from highest to lowest
    importance = importance.sort_values(
        by= "Importance",
        ascending= False
    )
    print("\nFEATURE IMPORTANCE RESULTS: ")
    print(importance)

    #visualize future importance
    plt.figure(figsize=(10,6))

    sns.barplot(
        data = importance,
        x= "Importance",
        y = "Feature"
    )

    plt.title("Feature Importance- Revenue Prediction")
    plt.xlabel("Absolute Coefficient")
    plt.ylabel("Features")

    plt.tight_layout()
    plt.savefig(
        "reports/feature_importance.png",
        dpi = 300
    )
    plt.show()
    print("Feature importance analysis completed!")

def compare_models(X_train, X_test, y_train, y_test):
    print("\nCOMPARING MACHINE LEARNING MODELS...")

    #creating the models...
    models = {
        "Linear Regression": LinearRegression(),
        "Decision Tree": DecisionTreeRegressor(random_state=42),
        "Random Forest": RandomForestRegressor(
            n_estimators= 100,
            random_state = 42
        )
    }

    results = []

    #training and eavluating each model
    for name, model in models.items():
        print("\nTraining {name}...")

        model.fit(X_train, y_train)

        predictions = model.predict(X_test)
        mae = mean_absolute_error(y_test, predictions)
        rmse = mean_squared_error(y_test, predictions)** 0.5
        r2 = r2_score(y_test, predictions)

        results.append({
            "Model": name,
            "MAE": mae,
            "RMSE": rmse,
            "R-squared": r2
        })
    #Creating results table
    results_df = pd.DataFrame(results)

    results_df = results_df.sort_values(
        by = "R-squared",
        ascending = False
    )

    print("\nMODEL COMPARISON RESULTS: ")
    print(results_df)

    return results_df, models

def perfom_cross_validation(X_train, y_train):
    print("\nPERFOMING 5-FOLD CROSS-VALIDATION...")

    models = {
        "Linear Regression": LinearRegression(),
        "Decision Tree": DecisionTreeRegressor(
            random_state= 42
        ),

        "Random Forest": RandomForestRegressor(
            n_estimators=100,
            random_state= 42
        )
    }

    for name, model in models.items():
        scores = cross_val_score(
            model,
            X_train,
            y_train,
            cv = 5,
            scoring = "r2"
        )

        print(f"\n{name}")
        print("Individual R-shaped scores: ", scores)
        print("Average R-squared:", scores.mean())
        print("Standard deviation:", scores.std())

def compare_training_testing_perfomance(X_train, X_test, y_train, y_test):
    print("\nTRAINING VS TESTING PERFOMANCE")

    models = {
        "Linear Regression": LinearRegression(),
        "Decision Tree": DecisionTreeRegressor(random_state= 42),
        "Random Forest": RandomForestRegressor(
            n_estimators= 100,
            random_state= 42
        )
    }

    for name, model in models.items():
        #training the model
        model.fit(X_train, y_train)

        # Make predictions on training and testing data
        train_predictions = model.predict(X_train)
        test_predictions = model.predict(X_test)

        # calculate R-squared scores
        train_r2 = r2_score(y_train, train_predictions)
        test_r2 = r2_score(y_test, test_predictions)

        #calculate the generalisation gap
        gap = train_r2 - test_r2

        print(f"\n{name}")
        print(f"Training R-squared: {train_r2:.4f}")
        print(f"Testing R-squared: {test_r2:.4f}")
        print(f"Generalisation gap: {gap:.4f}")

def calculate_feature_importance(model, X_train):
    print("\nFEATURE IMPORTANCE ANALYSIS")

    importance = model.feature_importances_

    feature_importance = pd.DataFrame({
        "Feature": X_train.columns,
        "Importance": importance
    })  
    feature_importance = feature_importance.sort_values(
        by = "Importance",
        ascending = False
    )   

    print(feature_importance)
    return feature_importance

def visualize_feature_importance(feature_importance):
    plt.figure(figsize=(9,5))
    plt.barh(
        feature_importance["Feature"],
        feature_importance["Importance"]
    )

    plt.xlabel("Importance Score")
    plt.ylabel("Features")
    plt.title("Random Forest Feature Importance")

    plt.gca().invert_yaxis()
    plt.tight_layout()
    plt.savefig(
        "reports/random_forest_features_importance.png",
        dpi = 300
    )
    plt.show()
    print("\n Feature importance graph saved successfully!")

def save_model(model, filename):
    os.makedirs("models", exist_ok= True)
    joblib.dump(model, f"models/{filename}")
    print(f"\nModel saved successfuly as {filename}!")

def load_model(filename):
    model = joblib.load(f"models/{filename}")

    print(f"\nModel loaded successfully from {filename}!")
    return model