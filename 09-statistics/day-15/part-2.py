import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error
from scipy.stats import linregress

# Q1. Create a simple linear regression model using study hours to predict examination marks.
data = pd.DataFrame({
    "Study_Hours": [1, 2, 3, 4, 5, 6],
    "Marks": [20, 30, 40, 50, 60, 70]
})

model = linregress(data["Study_Hours"], data["Marks"])

print("\nSlope:", model.coef_[0])
print("Intercept:", model.intercept_)

# Q2. Predict marks for a student who studies for 7 hours.
prediction = model.predict(
    pd.DataFrame({"Study_Hours": [7]})
)

print("\nPredicted marks:", prediction[0])

# Q3. Calculate residuals for a set of actual and predicted values.
actual = np.array([50, 60, 70, 80])
predicted = np.array([48, 65, 68, 75])

residuals = actual - predicted

print("\nResiduals:", residuals)

# Q4. Calculate R-squared for actual and predicted values.
actual = np.array([10, 20, 30, 40, 50])
predicted = np.array([12, 18, 29, 42, 48])

r2 = r2_score(actual, predicted)

print("\nR-squared:", r2)

# Q5. Calculate MAE, MSE and RMSE for a prediction model.
actual = np.array([100, 150, 200, 250, 300])
predicted = np.array([110, 140, 210, 240, 290])

mae = mean_absolute_error(actual, predicted)
mse = mean_squared_error(actual, predicted)
rmse = np.sqrt(mse)

print("\nMAE:", mae)
print("MSE:", mse)
print("RMSE:", rmse)

# Q6. Train a regression model to predict sales using advertising.
data = pd.DataFrame({
    "Advertising": [5, 10, 15, 20, 25, 30, 35, 40],
    "Sales": [20, 30, 40, 48, 60, 68, 80, 90]
})

X = data[["Advertising"]]
y = data["Sales"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42
)

model = LinearRegression()
model.fit(X_train, y_train)

predictions = model.predict(X_test)

print("\nActual:", y_test.values)
print("Predictions:", predictions)

# Q7. Compare model performance using MAE and RMSE.
mae = mean_absolute_error(y_test, predictions)
rmse = np.sqrt(mean_squared_error(y_test, predictions))

print("\nMAE:", mae)
print("RMSE:", rmse)

# Q8. Build a regression model using product price to predict units sold.
data = pd.DataFrame({
    "Price": [10, 15, 20, 25, 30, 35],
    "Units_Sold": [100, 90, 80, 70, 60, 50]
})

model = LinearRegression()
model.fit(data[["Price"]], data["Units_Sold"])

print("\nPrice coefficient:", model.coef_[0])

prediction = model.predict(
    pd.DataFrame({"Price": [40]})
)

print("Predicted units sold at price 40:", prediction[0])

# Q9. Compare two models using their test-set RMSE.
actual = np.array([100, 200, 300, 400, 500])

predictions_model_1 = np.array([110, 190, 310, 390, 510])
predictions_model_2 = np.array([105, 205, 295, 405, 495])

rmse_1 = np.sqrt(
    mean_squared_error(actual, predictions_model_1)
)

rmse_2 = np.sqrt(
    mean_squared_error(actual, predictions_model_2)
)

print("\nModel 1 RMSE:", rmse_1)
print("Model 2 RMSE:", rmse_2)

if rmse_1 < rmse_2:
    print("Model 1 has lower RMSE.")
else:
    print("Model 2 has lower RMSE.")

# Q10. Train a regression model and interpret its slope.
data = pd.DataFrame({
    "Experience": [1, 2, 3, 4, 5, 6],
    "Salary": [20000, 25000, 30000, 35000, 40000, 45000]
})

model = LinearRegression()
model.fit(data[["Experience"]], data["Salary"])

print("\nSalary increase per additional experience unit:")
print(model.coef_[0])

print("Intercept:", model.intercept_)

# independent challenge
# A retail business has recorded advertising expenditure and monthly sales.

# Build a simple linear regression model that:
# 1. Uses advertising expenditure as X.
# 2. Uses sales as Y.
# 3. Splits the data into training and testing sets.
# 4. Trains a regression model.
# 5. Displays the intercept and slope.
# 6. Predicts sales for new advertising expenditure.
# 7. Calculates R-squared, MAE, MSE and RMSE.
# 8. Displays a regression line and residual plot.
# 9. Writes a short business interpretation.

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import (r2_score, mean_absolute_error, mean_squared_error)

# CREATE DATASET
data = pd.DataFrame({
    "Advertising": [
        10, 12, 15, 18, 20, 22,
        25, 28, 30, 32, 35, 38,
        40, 42, 45, 48, 50, 55
    ],
    "Sales": [
        30, 35, 42, 48, 52, 57,
        62, 70, 73, 78, 85, 90,
        95, 98, 105, 112, 115, 125
    ]
})

print("\nDATASET")
print(data)

# DEFINE X AND Y
X = data[["Advertising"]]
y = data["Sales"]

# SPLIT DATA
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42
)

# TRAIN MODEL
model = LinearRegression()
model.fit(X_train, y_train)

# DISPLAY COEFFICIENTS
print("\nMODEL COEFFICIENTS")
print("Intercept:", model.intercept_)
print("Slope:", model.coef_[0])

# PREDICT TEST DATA
y_pred = model.predict(X_test)

results = pd.DataFrame({
    "Actual_Sales": y_test.values,
    "Predicted_Sales": y_pred
})

results["Residual"] = (
    results["Actual_Sales"] - results["Predicted_Sales"]
)

print("\nTEST PREDICTIONS")
print(results)

# EVALUATE MODEL
r2 = r2_score(y_test, y_pred)

mae = mean_absolute_error(y_test, y_pred)

mse = mean_squared_error(y_test, y_pred)

rmse = np.sqrt(mse)

print("\nMODEL EVALUATION")
print("R-squared:", r2)
print("MAE:", mae)
print("MSE:", mse)
print("RMSE:", rmse)

# PREDICT NEW SALES
new_data = pd.DataFrame({
    "Advertising": [25, 40, 60]
})

new_predictions = model.predict(new_data)

prediction_results = new_data.copy()
prediction_results["Predicted_Sales"] = new_predictions

print("\nNEW SALES PREDICTIONS")
print(prediction_results)

# VISUALIZE REGRESSION LINE
plt.figure(figsize=(9, 5))

plt.scatter(
    X["Advertising"],
    y,
    label="Actual Sales"
)

plt.plot(
    X["Advertising"],
    model.predict(X),
    label="Regression Line"
)

plt.xlabel("Advertising Expenditure")
plt.ylabel("Sales")
plt.title("Retail Advertising vs Sales")
plt.legend()
plt.grid(alpha=0.3)

plt.tight_layout()
plt.show()

# RESIDUAL PLOT
plt.figure(figsize=(9, 5))

plt.scatter(
    y_pred,
    results["Residual"]
)

plt.axhline(y=0, linestyle="--")

plt.xlabel("Predicted Sales")
plt.ylabel("Residual")
plt.title("Residual Analysis")

plt.tight_layout()
plt.show()


# BUSINESS INTERPRETATION
print("\nBUSINESS INTERPRETATION")

print(
    f"Every additional advertising unit is associated with "
    f"{model.coef_[0]:.2f} additional predicted sales units."
)

print(f"Test R-squared: {r2:.3f}")
print(f"Test MAE: {mae:.3f}")
print(f"Test RMSE: {rmse:.3f}")

print(
    "\nThe model identifies an association between advertising "
    "and sales. It does not establish a causal relationship."
)


