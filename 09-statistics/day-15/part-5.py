import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_absolute_error
import statsmodels.api as sm

# CREATE DATASET
np.random.seed(42)

n = 200

practice_df = pd.DataFrame({
    "Advertising": np.random.randint(100, 1000, n),
    "Price": np.random.randint(10, 100, n),
    "Discount": np.random.randint(0, 30, n),
    "Website_Traffic": np.random.randint(500, 10000, n),
    "Customer_Rating": np.random.uniform(1, 5, n)
})

practice_df["Sales"] = (
    500
    + 3 * practice_df["Advertising"]
    - 15 * practice_df["Price"]
    + 20 * practice_df["Discount"]
    + 0.08 * practice_df["Website_Traffic"]
    + np.random.normal(0, 100, n)
)

X = practice_df.drop(columns="Sales")
y = practice_df["Sales"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42
)

# Q1. Train a regression model using Advertising and Price.
# Calculate its training and testing R-squared.
features = ["Advertising", "Price"]

model = LinearRegression()

model.fit(X_train[features], y_train)

print("Training R2:", r2_score(
    y_train, model.predict(X_train[features])
))

print("Testing R2:", r2_score(
    y_test, model.predict(X_test[features])
))

# Q2. Calculate adjusted R-squared for a model using Advertising, Price and Discount.
features = ["Advertising", "Price", "Discount"]

ols = sm.OLS(
    y_train,
    sm.add_constant(X_train[features])
).fit()

print("R-squared:", ols.rsquared)
print("Adjusted R-squared:", ols.rsquared_adj)

# Q3. Compare R-squared and adjusted R-squared for a model containing all available predictors.
ols = sm.OLS(
    y_train,
    sm.add_constant(X_train)
).fit()

print("R-squared:", round(ols.rsquared, 4))
print("Adjusted R-squared:", round(ols.rsquared_adj, 4))

# Q4. Train models using 1, 2, 3 and 4 predictors.
# Store their adjusted R-squared values in a DataFrame.
feature_groups = [
    ["Advertising"],
    ["Advertising", "Price"],
    ["Advertising", "Price", "Discount"],
    ["Advertising", "Price", "Discount", "Website_Traffic"]
]

results = []

for features in feature_groups:

    ols = sm.OLS(
        y_train,
        sm.add_constant(X_train[features])
    ).fit()

    results.append({
        "Number_of_Predictors": len(features),
        "Adjusted_R2": ols.rsquared_adj
    })

print(pd.DataFrame(results))

# Q5. Identify which of the four models above has the highest adjusted R-squared.
results_df = pd.DataFrame(results)

print(
    results_df.loc[
        results_df["Adjusted_R2"].idxmax()
    ]
)

# Q6. Calculate the difference between training R-squared
# and testing R-squared for a model with all predictors.
model = LinearRegression()

model.fit(X_train, y_train)

train_r2 = r2_score(
    y_train, model.predict(X_train)
)

test_r2 = r2_score(
    y_test, model.predict(X_test)
)

print("Training R2:", train_r2)
print("Testing R2:", test_r2)
print("R2 Difference:", train_r2 - test_r2)

# Q7. Calculate testing MAE and testing R-squared using Advertising, Price and Website_Traffic.
features = ["Advertising", "Price", "Website_Traffic"]

model = LinearRegression()

model.fit(X_train[features], y_train)

predictions = model.predict(X_test[features])

print("Testing R2:", r2_score(y_test, predictions))
print("Testing MAE:", mean_absolute_error(y_test, predictions))

# Q8. Compare two models: one using two predictors and
# another using all predictors. Compare their test R-squared.
model_a = LinearRegression()
model_b = LinearRegression()

model_a.fit(
    X_train[["Advertising", "Price"]],
    y_train
)

model_b.fit(X_train, y_train)

pred_a = model_a.predict(
    X_test[["Advertising", "Price"]]
)

pred_b = model_b.predict(X_test)

print("Model A Test R2:", r2_score(y_test, pred_a))
print("Model B Test R2:", r2_score(y_test, pred_b))

# Q9. Calculate adjusted R-squared for a model with Advertising, Price and Customer_Rating.
features = ["Advertising", "Price", "Customer_Rating"]

ols = sm.OLS(
    y_train,
    sm.add_constant(X_train[features])
).fit()

print("Adjusted R2:", ols.rsquared_adj)

# Q10. Create a comparison report for four models containing
# predictor count, training R-squared, adjusted R-squared, testing R-squared and testing MAE.
feature_groups = [
    ["Advertising", "Price"],
    ["Advertising", "Price", "Discount"],
    ["Advertising", "Price", "Website_Traffic"],
    list(X_train.columns)
]

report = []

for features in feature_groups:

    model = LinearRegression()

    model.fit(X_train[features], y_train)

    train_pred = model.predict(X_train[features])
    test_pred = model.predict(X_test[features])

    ols = sm.OLS(
        y_train,
        sm.add_constant(X_train[features])
    ).fit()

    report.append({
        "Predictors": len(features),
        "Training_R2": r2_score(y_train, train_pred),
        "Adjusted_R2": ols.rsquared_adj,
        "Testing_R2": r2_score(y_test, test_pred),
        "Testing_MAE": mean_absolute_error(y_test, test_pred)
    })

print(pd.DataFrame(report).round(4))

# independent challenge
# Imagine you're working as a Data Analyst for an e-commerce company.

# The company wants to predict sales using five variables:
# - Advertising expenditure
# - Product price
# - Discount percentage
# - Website traffic
# - Customer rating
# Your task is to build and compare three regression models.

# Requirements:
# 1. Create the dataset.
# 2. Build three models with different predictor combinations.
# 3. Calculate training R².
# 4. Calculate adjusted R².
# 5. Calculate testing R².
# 6. Calculate testing MAE.
# 7. Identify the best model using adjusted R² and examine its testing performance.

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_absolute_error
import statsmodels.api as sm

# CREATE DATASET
np.random.seed(100)

n = 250

data = pd.DataFrame({
    "Advertising": np.random.randint(100, 1500, n),
    "Price": np.random.randint(20, 200, n),
    "Discount": np.random.randint(0, 40, n),
    "Website_Traffic": np.random.randint(500, 15000, n),
    "Customer_Rating": np.random.uniform(1, 5, n)
})

data["Sales"] = (
    800
    + 2.5 * data["Advertising"]
    - 12 * data["Price"]
    + 25 * data["Discount"]
    + 0.06 * data["Website_Traffic"]
    + np.random.normal(0, 150, n)
)

# SPLIT DATA
X = data.drop(columns="Sales")
y = data["Sales"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42
)

# DEFINE THREE MODELS

models = {
    "Model A": ["Advertising", "Price"],
    "Model B": ["Advertising", "Price", "Discount"],
    "Model C": [
        "Advertising",
        "Price",
        "Discount",
        "Website_Traffic",
        "Customer_Rating"
    ]
}

# TRAIN AND COMPARE MODELS

results = []

for name, features in models.items():

    model = LinearRegression()

    model.fit(X_train[features], y_train)

    train_pred = model.predict(X_train[features])
    test_pred = model.predict(X_test[features])

    ols = sm.OLS(
        y_train,
        sm.add_constant(X_train[features])
    ).fit()

    results.append({
        "Model": name,
        "Predictors": len(features),
        "Training_R2": r2_score(y_train, train_pred),
        "Adjusted_R2": ols.rsquared_adj,
        "Testing_R2": r2_score(y_test, test_pred),
        "Testing_MAE": mean_absolute_error(y_test, test_pred)
    })

# DISPLAY COMPARISON
comparison = pd.DataFrame(results)

print("\nMODEL COMPARISON")
print(comparison.round(4).to_string(index=False))

# IDENTIFY BEST MODEL BY ADJUSTED R-SQUARED
best_model = comparison.loc[
    comparison["Adjusted_R2"].idxmax()
]

print("\nBEST MODEL BY ADJUSTED R-SQUARED")
print(best_model)

# CHECK ITS TESTING PERFORMANCE
print("\nBEST MODEL TESTING PERFORMANCE")

print("Testing R2:", round(best_model["Testing_R2"], 4))
print("Testing MAE:", round(best_model["Testing_MAE"], 2))

print("\nChallenge completed!")


