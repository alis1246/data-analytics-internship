import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error

# CREATE DATASET AND MODEL
np.random.seed(42)

n = 150

df = pd.DataFrame({
    "Advertising": np.random.randint(100, 1000, n),
    "Price": np.random.randint(10, 100, n)
})

df["Sales"] = (
    400
    + 3 * df["Advertising"]
    - 12 * df["Price"]
    + np.random.normal(0, 100, n)
)

X = df[["Advertising", "Price"]]
y = df["Sales"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42
)

model = LinearRegression()
model.fit(X_train, y_train)

predictions = model.predict(X_test)

residuals = y_test - predictions

# Q1. Create a DataFrame containing actual, predicted and residual values.
results = pd.DataFrame({
    "Actual": y_test,
    "Predicted": predictions,
    "Residual": residuals
})

print(results.head())

# Q2. Calculate the mean residual.
print("Mean Residual:", residuals.mean())

# Q3. Calculate the standard deviation of residuals.
print("Residual Standard Deviation:", residuals.std())

# Q4. Find the five observations with the largest absolute residuals.
results["Absolute_Residual"] = results["Residual"].abs()

print(results.nlargest(5, "Absolute_Residual"))

# Q5. Count how many predictions were overestimated and underestimated.
print("Overestimated:", (residuals < 0).sum())
print("Underestimated:", (residuals > 0).sum())

# Q6. Calculate MAE and RMSE using residuals.
mae = residuals.abs().mean()
rmse = np.sqrt(np.mean(residuals ** 2))

print("MAE:", mae)
print("RMSE:", rmse)

# Q7. Identify observations where absolute residual exceeds 150.
large_errors = results[
    results["Absolute_Residual"] > 150
]

print(large_errors)

# Q8. Calculate the percentage of predictions having absolute residual below 100.
percentage = (
    (residuals.abs() < 100).mean() * 100
)

print("Percentage:", round(percentage, 2), "%")

# Q9. Group residuals into positive and negative values and calculate their average.
results["Error_Type"] = np.where(
    results["Residual"] >= 0,
    "Underestimated",
    "Overestimated"
)

print(results.groupby("Error_Type")["Residual"].mean())

# Q10. Find the observation with the largest absolute
# residual and display its actual and predicted values.
largest_error = results.loc[
    results["Absolute_Residual"].idxmax()
]

print(largest_error)

# independent challenge
# You're analyzing sales predictions for an online store.
# Your task is to:
# 1. Generate a sales dataset.
# 2. Train a regression model.
# 3. Calculate residuals.
# 4. Identify the 10 largest prediction errors.
# 5. Calculate MAE and RMSE.
# 6. Find the percentage of predictions within an error of 150 units.
# 7. Visualize residuals against predicted sales.
# 8. Write a short interpretation based on the results.

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error

# 1. CREATE DATASET
np.random.seed(100)

n = 200

df = pd.DataFrame({
    "Advertising": np.random.randint(100, 1500, n),
    "Price": np.random.randint(20, 200, n),
    "Traffic": np.random.randint(500, 15000, n)
})

df["Sales"] = (
    700
    + 2.5 * df["Advertising"]
    - 10 * df["Price"]
    + 0.07 * df["Traffic"]
    + np.random.normal(0, 150, n)
)

# 2. TRAIN MODEL
X = df.drop(columns="Sales")
y = df["Sales"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42
)

model = LinearRegression()
model.fit(X_train, y_train)

predictions = model.predict(X_test)

# 3. CALCULATE RESIDUALS
results = pd.DataFrame({
    "Actual": y_test,
    "Predicted": predictions
})

results["Residual"] = (
    results["Actual"] - results["Predicted"]
)

results["Absolute_Error"] = results["Residual"].abs()

# 4. DISPLAY LARGEST ERRORS
print("TOP 10 LARGEST ERRORS")

print(
    results.nlargest(10, "Absolute_Error").round(2)
)

# 5. CALCULATE PERFORMANCE
mae = mean_absolute_error(y_test, predictions)

rmse = np.sqrt(
    mean_squared_error(y_test, predictions)
)

print("\nMODEL PERFORMANCE")
print("MAE:", round(mae, 2))
print("RMSE:", round(rmse, 2))

# 6. CALCULATE PREDICTIONS WITHIN 150 UNITS
accuracy_percentage = (
    (results["Absolute_Error"] <= 150).mean() * 100
)

print(
    "Predictions within 150 units:",
    round(accuracy_percentage, 2),
    "%"
)

# 7. RESIDUAL PLOT
plt.figure(figsize=(8, 5))

plt.scatter(
    results["Predicted"],
    results["Residual"],
    alpha=0.7
)

plt.axhline(0, linestyle="--")

plt.xlabel("Predicted Sales")
plt.ylabel("Residual")
plt.title("Residual Analysis")

plt.show()

# 8. INTERPRETATION
print("\nANALYTICAL SUMMARY")

print("Average residual:", round(results["Residual"].mean(), 2))
print("Largest error:", round(results["Absolute_Error"].max(), 2))
print("Average absolute error:", round(mae, 2))

print("\nChallenge completed!")


