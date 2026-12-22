import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import (
    r2_score,
    mean_absolute_error,
    mean_squared_error
)

# 1. CREATE A BUSINESS DATASET

np.random.seed(42)

number_of_records = 200

business_data = pd.DataFrame({
    "Advertising": np.random.randint(100, 1000, number_of_records),
    "Price": np.random.randint(10, 100, number_of_records),
    "Discount": np.random.randint(0, 30, number_of_records),
    "Website_Traffic": np.random.randint(500, 10000, number_of_records)
})

# Generate sales using multiple influencing variables.
# Random noise makes the data more realistic.

noise = np.random.normal(0, 100, number_of_records)

business_data["Sales"] = (
    500
    + 3 * business_data["Advertising"]
    - 15 * business_data["Price"]
    + 20 * business_data["Discount"]
    + 0.08 * business_data["Website_Traffic"]
    + noise
)

print("Dataset Preview:")
print(business_data.head())

print("\nDataset Information:")
print(business_data.info())

# 2. DEFINE INDEPENDENT AND DEPENDENT VARIABLES
X = business_data[
    ["Advertising", "Price", "Discount", "Website_Traffic"]
]

y = business_data["Sales"]

print("\nIndependent Variables:")
print(X.head())

print("\nDependent Variable:")
print(y.head())

# 3. SPLIT DATA INTO TRAINING AND TESTING SETS

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

print("\nTraining Records:", len(X_train))
print("Testing Records:", len(X_test))

# 4. BUILD AND TRAIN THE MODEL

model = LinearRegression()

model.fit(X_train, y_train)

print("\nModel Training Completed!")

# 5. UNDERSTAND THE MODEL COEFFICIENTS

print("\nIntercept:")
print(model.intercept_)

coefficient_table = pd.DataFrame({
    "Feature": X.columns,
    "Coefficient": model.coef_
})

print("\nRegression Coefficients:")
print(coefficient_table)

# 6. MAKE PREDICTIONS

y_pred = model.predict(X_test)

prediction_results = pd.DataFrame({
    "Actual_Sales": y_test.values,
    "Predicted_Sales": y_pred
})

prediction_results["Difference"] = (
    prediction_results["Actual_Sales"]
    - prediction_results["Predicted_Sales"]
)

print("\nActual vs Predicted Sales:")
print(prediction_results.head(10))

# 7. EVALUATE MODEL PERFORMANCE

r2 = r2_score(y_test, y_pred)

mae = mean_absolute_error(y_test, y_pred)

mse = mean_squared_error(y_test, y_pred)

rmse = np.sqrt(mse)

n = len(y_test)
p = X_test.shape[1]

adjusted_r2 = 1 - (
    (1 - r2) * (n - 1) / (n - p - 1)
)

print("\nMODEL PERFORMANCE")
print("R-squared:", round(r2, 4))
print("Adjusted R-squared:", round(adjusted_r2, 4))
print("MAE:", round(mae, 2))
print("MSE:", round(mse, 2))
print("RMSE:", round(rmse, 2))

# 8. PREDICT SALES FOR A NEW BUSINESS SCENARIO

new_business_data = pd.DataFrame({
    "Advertising": [600],
    "Price": [50],
    "Discount": [15],
    "Website_Traffic": [5000]
})

predicted_sales = model.predict(new_business_data)

print("\nNEW BUSINESS SCENARIO")
print("Advertising:", new_business_data["Advertising"].iloc[0])
print("Price:", new_business_data["Price"].iloc[0])
print("Discount:", new_business_data["Discount"].iloc[0])
print("Website Traffic:", new_business_data["Website_Traffic"].iloc[0])
print("Predicted Sales:", round(predicted_sales[0], 2))

# 9. VISUALIZE ACTUAL VS PREDICTED VALUES

plt.figure(figsize=(8, 6))

plt.scatter(
    y_test,
    y_pred,
    alpha=0.7
)

minimum_value = min(y_test.min(), y_pred.min())
maximum_value = max(y_test.max(), y_pred.max())

plt.plot(
    [minimum_value, maximum_value],
    [minimum_value, maximum_value],
    linestyle="--"
)

plt.xlabel("Actual Sales")
plt.ylabel("Predicted Sales")
plt.title("Actual vs Predicted Sales - Multiple Regression")
plt.tight_layout()
plt.show()

# 10. FEATURE CORRELATION

correlation_matrix = business_data.corr(numeric_only=True)

print("\nCorrelation Matrix:")
print(correlation_matrix)

plt.figure(figsize=(9, 6))

sns.heatmap(
    correlation_matrix,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Business Variable Correlation Matrix")
plt.tight_layout()
plt.show()

# PRACTICE QUESTIONS
# Q1. Create a new column called Advertising_Per_Visitor by
# dividing Advertising by Website_Traffic.

business_data["Advertising_Per_Visitor"] = (
    business_data["Advertising"]
    / business_data["Website_Traffic"]
)

print(business_data[
    ["Advertising", "Website_Traffic", "Advertising_Per_Visitor"]
].head())

# Q2. Train a multiple regression model using only Advertising,
# Price and Website_Traffic to predict Sales.

features_q2 = ["Advertising", "Price", "Website_Traffic"]

X_q2 = business_data[features_q2]
y_q2 = business_data["Sales"]

X_train_q2, X_test_q2, y_train_q2, y_test_q2 = train_test_split(
    X_q2,
    y_q2,
    test_size=0.20,
    random_state=42
)

model_q2 = LinearRegression()

model_q2.fit(X_train_q2, y_train_q2)

predictions_q2 = model_q2.predict(X_test_q2)

print("Q2 R-squared:", r2_score(y_test_q2, predictions_q2))

# Q3. Display the regression coefficients in descending order of their absolute magnitude.

coefficient_ranking = pd.DataFrame({
    "Feature": X.columns,
    "Coefficient": model.coef_
})

coefficient_ranking["Absolute_Coefficient"] = (
    coefficient_ranking["Coefficient"].abs()
)

coefficient_ranking = coefficient_ranking.sort_values(
    by="Absolute_Coefficient",
    ascending=False
)

print(coefficient_ranking)

# Q4. Calculate the average absolute prediction error for the main model.

absolute_errors = np.abs(y_test.values - y_pred)

print("Average Absolute Error:", absolute_errors.mean())

# Q5. Identify the five test records with the largest absolute prediction errors.

largest_errors = prediction_results.copy()

largest_errors["Absolute_Error"] = (
    largest_errors["Difference"].abs()
)

print(
    largest_errors.sort_values(
        by="Absolute_Error",
        ascending=False
    ).head(5)
)

# Q6. Calculate the percentage error for each test prediction.

percentage_errors = (
    np.abs(y_test.values - y_pred)
    / np.maximum(np.abs(y_test.values), 1e-8)
) * 100

print("First 10 Percentage Errors:")
print(percentage_errors[:10])

# Q7. Calculate the correlation of every independent variable
# with Sales and sort the results by absolute correlation.

sales_correlations = (
    business_data.corr(numeric_only=True)["Sales"]
    .drop("Sales")
)

print(
    sales_correlations.reindex(
        sales_correlations.abs().sort_values(ascending=False).index
    )
)

# Q8. Train a model using Advertising, Discount and
# Website_Traffic. Compare its test R-squared with the main model.

features_q8 = ["Advertising", "Discount", "Website_Traffic"]

X_q8 = business_data[features_q8]
y_q8 = business_data["Sales"]

X_train_q8, X_test_q8, y_train_q8, y_test_q8 = train_test_split(
    X_q8,
    y_q8,
    test_size=0.20,
    random_state=42
)

model_q8 = LinearRegression()

model_q8.fit(X_train_q8, y_train_q8)

predictions_q8 = model_q8.predict(X_test_q8)

print("Main Model R-squared:", r2_score(y_test, y_pred))
print("Reduced Model R-squared:", r2_score(y_test_q8, predictions_q8))

# Q9. Predict Sales for three different business scenarios.

scenarios_q9 = pd.DataFrame({
    "Advertising": [300, 600, 900],
    "Price": [40, 50, 60],
    "Discount": [10, 15, 20],
    "Website_Traffic": [3000, 5000, 8000]
})

scenario_predictions = model.predict(scenarios_q9)

scenarios_q9["Predicted_Sales"] = scenario_predictions

print(scenarios_q9)


# Q10. Create a table containing actual sales, predicted sales,
# residuals and absolute residuals for all test records.

complete_evaluation = pd.DataFrame({
    "Actual_Sales": y_test.values,
    "Predicted_Sales": y_pred
})

complete_evaluation["Residual"] = (
    complete_evaluation["Actual_Sales"]
    - complete_evaluation["Predicted_Sales"]
)

complete_evaluation["Absolute_Residual"] = (
    complete_evaluation["Residual"].abs()
)

print(complete_evaluation.head(10))

print("\nMean Absolute Residual:")
print(complete_evaluation["Absolute_Residual"].mean())

# The company wants to predict the number of products sold based on:
# - Advertising expenditure
# - Product price
# - Discount percentage
# - Website visitors
# Build a multiple linear regression model to predict Units_Sold.
# Your solution should include:
# 1. Dataset creation.
# 2. Feature and target separation.
# 3. Train-test split.
# 4. Model training.
# 5. Coefficient interpretation.
# 6. R², MAE and RMSE evaluation.
# 7. Prediction for a new business scenario.

np.random.seed(100)

number_of_records = 150

demand_data = pd.DataFrame({
    "Advertising": np.random.randint(100, 1500, number_of_records),
    "Price": np.random.randint(20, 200, number_of_records),
    "Discount": np.random.randint(0, 40, number_of_records),
    "Website_Visitors": np.random.randint(500, 15000, number_of_records)
})

noise = np.random.normal(0, 30, number_of_records)

demand_data["Units_Sold"] = (
    100
    + 0.8 * demand_data["Advertising"]
    - 1.5 * demand_data["Price"]
    + 4 * demand_data["Discount"]
    + 0.025 * demand_data["Website_Visitors"]
    + noise
)

# 1. SEPARATE FEATURES AND TARGET

X_challenge = demand_data[
    ["Advertising", "Price", "Discount", "Website_Visitors"]
]

y_challenge = demand_data["Units_Sold"]

# 2. SPLIT DATA

X_train_challenge, X_test_challenge, y_train_challenge, y_test_challenge = (
    train_test_split(
        X_challenge,
        y_challenge,
        test_size=0.20,
        random_state=42
    )
)

# 3. TRAIN MODEL

challenge_model = LinearRegression()

challenge_model.fit(
    X_train_challenge,
    y_train_challenge
)

# 4. DISPLAY COEFFICIENTS

challenge_coefficients = pd.DataFrame({
    "Feature": X_challenge.columns,
    "Coefficient": challenge_model.coef_
})

print("\nCHALLENGE MODEL COEFFICIENTS")
print(challenge_coefficients)

print("\nIntercept:", challenge_model.intercept_)

# 5. MAKE PREDICTIONS

challenge_predictions = challenge_model.predict(X_test_challenge)

# 6. EVALUATE MODEL

challenge_r2 = r2_score(
    y_test_challenge,
    challenge_predictions
)

challenge_mae = mean_absolute_error(
    y_test_challenge,
    challenge_predictions
)

challenge_rmse = np.sqrt(
    mean_squared_error(
        y_test_challenge,
        challenge_predictions
    )
)

print("\nCHALLENGE MODEL PERFORMANCE")
print("R-squared:", round(challenge_r2, 4))
print("MAE:", round(challenge_mae, 2))
print("RMSE:", round(challenge_rmse, 2))

# 7. PREDICT A NEW BUSINESS SCENARIO

new_demand = pd.DataFrame({
    "Advertising": [800],
    "Price": [75],
    "Discount": [20],
    "Website_Visitors": [7000]
})

predicted_units = challenge_model.predict(new_demand)

print("\nNEW PRODUCT DEMAND PREDICTION")
print("Predicted Units Sold:", round(predicted_units[0], 2))


# 8. ACTUAL VS PREDICTED VISUALIZATION

plt.figure(figsize=(8, 6))

plt.scatter(
    y_test_challenge,
    challenge_predictions,
    alpha=0.7
)

minimum_value = min(
    y_test_challenge.min(),
    challenge_predictions.min()
)

maximum_value = max(
    y_test_challenge.max(),
    challenge_predictions.max()
)

plt.plot(
    [minimum_value, maximum_value],
    [minimum_value, maximum_value],
    linestyle="--"
)

plt.xlabel("Actual Units Sold")
plt.ylabel("Predicted Units Sold")
plt.title("Product Demand: Actual vs Predicted")

plt.tight_layout()
plt.show()