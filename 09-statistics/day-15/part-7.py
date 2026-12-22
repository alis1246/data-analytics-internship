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

errors = y_test.to_numpy() - predictions

# Q1. Calculate MAE using Scikit-learn.
print("MAE:", mean_absolute_error(y_test, predictions))

# Q2. Calculate MSE using Scikit-learn.
print("MSE:", mean_squared_error(y_test, predictions))

# Q3. Calculate RMSE using Scikit-learn.
print("RMSE:", np.sqrt(mean_squared_error(y_test, predictions)))

# Q4. Calculate MAE manually using NumPy.
print("Manual MAE:", np.mean(np.abs(errors)))

# Q5. Calculate MSE manually using NumPy.
print("Manual MSE:", np.mean(errors ** 2))

# Q6. Calculate RMSE manually using NumPy.
print("Manual RMSE:", np.sqrt(np.mean(errors ** 2)))

# Q7. Identify the five observations with the largest absolute prediction errors.
report = pd.DataFrame({
    "Actual": y_test,
    "Predicted": predictions,
    "Absolute_Error": np.abs(errors)
})

print(report.nlargest(5, "Absolute_Error"))

# Q8. Calculate the percentage of predictions having absolute error below 100.
percentage = (np.abs(errors) < 100).mean() * 100

print("Percentage:", round(percentage, 2), "%")

# Q9. Compare MAE and RMSE and calculate their difference.
mae = mean_absolute_error(y_test, predictions)
rmse = np.sqrt(mean_squared_error(y_test, predictions))

print("MAE:", mae)
print("RMSE:", rmse)
print("Difference:", rmse - mae)

# Q10. Create a report comparing MAE, MSE and RMSE
# for two regression models with different predictors.
feature_sets = [
    ["Advertising"],
    ["Advertising", "Price"]
]

results = []

for features in feature_sets:

    model = LinearRegression()
    model.fit(X_train[features], y_train)

    pred = model.predict(X_test[features])

    results.append({
        "Features": len(features),
        "MAE": mean_absolute_error(y_test, pred),
        "MSE": mean_squared_error(y_test, pred),
        "RMSE": np.sqrt(mean_squared_error(y_test, pred))
    })

print(pd.DataFrame(results).round(2))

# independent challenge
# Two regression models have been developed to predict daily sales. 
# Management wants to know which model produces smaller prediction errors.
# Your requirements:
# 1. Generate a sales dataset.
# 2. Train Model A using Advertising and Price.
# 3. Train Model B using Advertising, Price and Website Traffic.
# 4. Calculate MAE, MSE and RMSE for both models.
# 5. Create a comparison report.
# 6. Identify the model with lower RMSE.
# 7. Explain whether the model with lower RMSE also has lower MAE.

import numpy as np
import pandas as pd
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

# 2. SPLIT DATA
X = df.drop(columns="Sales")
y = df["Sales"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42
)

# 3. DEFINE MODELS
models = {
    "Model A": ["Advertising", "Price"],
    "Model B": ["Advertising", "Price", "Traffic"]
}

# 4. TRAIN AND EVALUATE
results = []

for name, features in models.items():

    model = LinearRegression()

    model.fit(X_train[features], y_train)

    predictions = model.predict(X_test[features])

    mae = mean_absolute_error(y_test, predictions)
    mse = mean_squared_error(y_test, predictions)
    rmse = np.sqrt(mse)

    results.append({
        "Model": name,
        "MAE": mae,
        "MSE": mse,
        "RMSE": rmse
    })

# 5. DISPLAY COMPARISON
comparison = pd.DataFrame(results)

print("MODEL COMPARISON")
print(comparison.round(2).to_string(index=False))

# 6. IDENTIFY BEST MODEL BY RMSE
best_model = comparison.loc[
    comparison["RMSE"].idxmin()
]

print("\nBEST MODEL BY RMSE")
print(best_model)

# 7. COMPARE MAE AND RMSE
print("\nERROR METRIC COMPARISON")

print(
    "Lower RMSE model also has lower MAE:",
    best_model["MAE"] == comparison["MAE"].min()
)

print("\nChallenge completed!")


