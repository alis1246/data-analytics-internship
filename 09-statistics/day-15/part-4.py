import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
from scipy import stats
import statsmodels.api as sm
from statsmodels.stats.outliers_influence import (variance_inflation_factor, OLSInfluence)
from statsmodels.stats.stattools import durbin_watson
from statsmodels.stats.diagnostic import het_breuschpagan

# CREATE DATASET AND TRAIN MODEL FOR PRACTICE QUESTIONS
np.random.seed(42)

number_of_records = 200

practice_data = pd.DataFrame({
    "Advertising": np.random.randint(100, 1000, number_of_records),
    "Price": np.random.randint(10, 100, number_of_records),
    "Discount": np.random.randint(0, 30, number_of_records),
    "Website_Traffic": np.random.randint(500, 10000, number_of_records)
})

practice_data["Advertising_Budget"] = (
    practice_data["Advertising"] * 1.05
    + np.random.normal(0, 15, number_of_records)
)

practice_errors = np.random.normal(
    0,
    100,
    number_of_records
)

practice_data["Sales"] = (
    500
    + 3 * practice_data["Advertising"]
    - 15 * practice_data["Price"]
    + 20 * practice_data["Discount"]
    + 0.08 * practice_data["Website_Traffic"]
    + practice_errors
)

practice_features = [
    "Advertising",
    "Advertising_Budget",
    "Price",
    "Discount",
    "Website_Traffic"
]

X_practice = practice_data[practice_features]
y_practice = practice_data["Sales"]

X_train_practice, X_test_practice, y_train_practice, y_test_practice = (
    train_test_split(
        X_practice,
        y_practice,
        test_size=0.20,
        random_state=42
    )
)

practice_model = LinearRegression()

practice_model.fit(
    X_train_practice,
    y_train_practice
)

practice_predictions = practice_model.predict(
    X_test_practice
)

practice_residuals = (
    y_test_practice - practice_predictions
)

practice_ols = sm.OLS(
    y_practice,
    sm.add_constant(X_practice)
).fit()

practice_influence = OLSInfluence(practice_ols)

# Q1. Display the three test observations with the largest absolute prediction errors.
practice_error_data = pd.DataFrame({
    "Actual_Sales": y_test_practice,
    "Predicted_Sales": practice_predictions,
    "Residual": practice_residuals
})

practice_error_data["Absolute_Error"] = (
    practice_error_data["Residual"].abs()
)

print(
    practice_error_data.sort_values(
        by="Absolute_Error",
        ascending=False
    ).head(3)
)

# Q2. Display all independent variables whose VIF is greater than 5.
practice_X_constant = sm.add_constant(X_practice)

practice_vif = pd.DataFrame({
    "Feature": practice_X_constant.columns,
    "VIF": [
        variance_inflation_factor(
            practice_X_constant.values,
            i
        )
        for i in range(practice_X_constant.shape[1])
    ]
})

high_vif_features = practice_vif[
    (practice_vif["Feature"] != "const")
    & (practice_vif["VIF"] > 5)
]

print(high_vif_features)

# Q3. Find the independent variable with the highest VIF.
highest_vif_feature = practice_vif[
    practice_vif["Feature"] != "const"
].sort_values(
    by="VIF",
    ascending=False
).head(1)

print(highest_vif_feature)

# Q4. Calculate the percentage of test predictions whose absolute residual is greater than 100.
large_error_count = (
    practice_residuals.abs() > 100
).sum()

large_error_percentage = (
    large_error_count / len(practice_residuals)
) * 100

print("Large Error Count:", large_error_count)
print("Large Error Percentage:", round(large_error_percentage, 2), "%")

# Q5. Plot residuals against Advertising to investigate whether a systematic pattern exists.
plt.figure(figsize=(8, 5))

plt.scatter(
    X_test_practice["Advertising"],
    practice_residuals,
    alpha=0.7
)

plt.axhline(
    y=0,
    linestyle="--"
)

plt.xlabel("Advertising")
plt.ylabel("Residuals")
plt.title("Advertising vs Residuals")

plt.tight_layout()
plt.show()

# Q6. Perform the Breusch-Pagan test for heteroscedasticity.
practice_bp_results = het_breuschpagan(
    practice_ols.resid,
    practice_ols.model.exog
)

print("Breusch-Pagan LM Statistic:", practice_bp_results[0])
print("Breusch-Pagan P-value:", practice_bp_results[1])
print("Breusch-Pagan F Statistic:", practice_bp_results[2])
print("Breusch-Pagan F P-value:", practice_bp_results[3])

# Q7. Calculate the percentage of observations whose
# absolute standardized residual is greater than 2.
practice_standardized_residuals = (
    practice_influence.resid_studentized_internal
)

unusual_count = (
    np.abs(practice_standardized_residuals) > 2
).sum()

unusual_percentage = (
    unusual_count / len(practice_standardized_residuals)
) * 100

print("Potentially Unusual Observations:", unusual_count)
print("Percentage:", round(unusual_percentage, 2), "%")

# Q8. Display the five observations with the highest Cook's distance.
practice_cooks_distance = (
    practice_influence.cooks_distance[0]
)

practice_cooks_data = pd.DataFrame({
    "Cooks_Distance": practice_cooks_distance
})

print(
    practice_cooks_data.sort_values(
        by="Cooks_Distance",
        ascending=False
    ).head(5)
)


# Q9. Compare the average absolute prediction error
# between the first and second halves of test predictions.
practice_absolute_errors = practice_residuals.abs()

midpoint = len(practice_absolute_errors) // 2

first_half_error = (
    practice_absolute_errors.iloc[:midpoint].mean()
)

second_half_error = (
    practice_absolute_errors.iloc[midpoint:].mean()
)

print("First Half Average Error:", round(first_half_error, 2))
print("Second Half Average Error:", round(second_half_error, 2))

# Q10. Create a diagnostic report containing R-squared,
# maximum predictor VIF, Durbin-Watson, Shapiro-Wilk p-value, and Breusch-Pagan p-value.
practice_shapiro = stats.shapiro(
    practice_residuals
)

practice_dw = durbin_watson(
    practice_ols.resid
)

practice_r2 = r2_score(
    y_test_practice,
    practice_predictions
)

maximum_vif = practice_vif.loc[
    practice_vif["Feature"] != "const",
    "VIF"
].max()

practice_diagnostic_report = pd.DataFrame({
    "Metric": [
        "Test R-squared",
        "Maximum Predictor VIF",
        "Durbin-Watson",
        "Shapiro-Wilk P-value",
        "Breusch-Pagan P-value"
    ],
    "Value": [
        practice_r2,
        maximum_vif,
        practice_dw,
        practice_shapiro.pvalue,
        practice_bp_results[1]
    ]
})

print(practice_diagnostic_report)

# indepenedent challenge
# Imagine you're working for a real-estate company.

# The company wants to predict house prices using:
# - Area
# - Number of bedrooms
# - House age
# - Distance from the city centre
# Your task is to build a multiple regression model and investigate its assumptions.

# Required work:
# 1. Create a housing dataset.
# 2. Train a multiple regression model.
# 3. Calculate residuals.
# 4. Check linearity.
# 5. Check homoscedasticity.
# 6. Check normality.
# 7. Calculate VIF.
# 8. Identify outliers and influential observations.
# 9. Prepare a diagnostic report.

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error
from scipy import stats
import statsmodels.api as sm
from statsmodels.stats.outliers_influence import (variance_inflation_factor, OLSInfluence)
from statsmodels.stats.diagnostic import het_breuschpagan

# 1. CREATE HOUSING DATASET
np.random.seed(100)
number_of_records = 200

housing_data = pd.DataFrame({
    "Area": np.random.randint(500, 3000, number_of_records),
    "Bedrooms": np.random.randint(1, 6, number_of_records),
    "House_Age": np.random.randint(1, 40, number_of_records),
    "Distance_From_City": np.random.uniform(
        1, 30, number_of_records
    )
})

noise = np.random.normal(
    0,
    500000,
    number_of_records
)

housing_data["House_Price"] = (
    500000
    + 2500 * housing_data["Area"]
    + 300000 * housing_data["Bedrooms"]
    - 12000 * housing_data["House_Age"]
    - 25000 * housing_data["Distance_From_City"]
    + noise
)

print("HOUSING DATASET")
print(housing_data.head())

# 2. DEFINE FEATURES AND TARGET
X_housing = housing_data[
    [
        "Area",
        "Bedrooms",
        "House_Age",
        "Distance_From_City"
    ]
]

y_housing = housing_data["House_Price"]

# 3. TRAIN-TEST SPLIT
X_train_housing, X_test_housing, y_train_housing, y_test_housing = (
    train_test_split(
        X_housing,
        y_housing,
        test_size=0.20,
        random_state=42
    )
)

# 4. TRAIN REGRESSION MODEL
housing_model = LinearRegression()

housing_model.fit(
    X_train_housing,
    y_train_housing
)

housing_predictions = housing_model.predict(
    X_test_housing
)

# 5. EVALUATE MODEL
housing_r2 = r2_score(
    y_test_housing,
    housing_predictions
)

housing_mae = mean_absolute_error(
    y_test_housing,
    housing_predictions
)

housing_rmse = np.sqrt(
    mean_squared_error(
        y_test_housing,
        housing_predictions
    )
)

print("\nHOUSING MODEL PERFORMANCE")
print("R-squared:", round(housing_r2, 4))
print("MAE:", round(housing_mae, 2))
print("RMSE:", round(housing_rmse, 2))

# 6. CALCULATE RESIDUALS

housing_residuals = (
    y_test_housing - housing_predictions
)

# 7. CHECK LINEARITY
plt.figure(figsize=(12, 9))

for index, feature in enumerate(X_housing.columns, start=1):

    plt.subplot(2, 2, index)

    plt.scatter(
        housing_data[feature],
        housing_data["House_Price"],
        alpha=0.6
    )

    plt.xlabel(feature)
    plt.ylabel("House Price")
    plt.title(f"{feature} vs House Price")

plt.tight_layout()
plt.show()

# 8. CHECK HOMOSCEDASTICITY
plt.figure(figsize=(8, 5))

plt.scatter(
    housing_predictions,
    housing_residuals,
    alpha=0.7
)

plt.axhline(
    y=0,
    linestyle="--"
)

plt.xlabel("Predicted House Price")
plt.ylabel("Residuals")
plt.title("Housing Residuals vs Predicted Values")

plt.tight_layout()
plt.show()

# Breusch-Pagan test

housing_X_test_constant = sm.add_constant(
    X_test_housing
)

housing_bp_results = het_breuschpagan(
    housing_residuals,
    housing_X_test_constant
)

print("\nHOUSING BREUSCH-PAGAN TEST")
print("LM Statistic:", housing_bp_results[0])
print("P-value:", housing_bp_results[1])

# 9. CHECK NORMALITY
plt.figure(figsize=(8, 5))

sns.histplot(
    housing_residuals,
    kde=True
)

plt.title("Housing Model Residual Distribution")

plt.tight_layout()
plt.show()

plt.figure(figsize=(8, 5))

stats.probplot(
    housing_residuals,
    dist="norm",
    plot=plt
)

plt.title("Housing Model Q-Q Plot")

plt.tight_layout()
plt.show()

housing_shapiro = stats.shapiro(
    housing_residuals
)

print("\nHOUSING SHAPIRO-WILK TEST")
print("Statistic:", housing_shapiro.statistic)
print("P-value:", housing_shapiro.pvalue)

# 10. CHECK MULTICOLLINEARITY
housing_X_constant = sm.add_constant(
    X_housing
)

housing_vif = pd.DataFrame({
    "Feature": housing_X_constant.columns,
    "VIF": [
        variance_inflation_factor(
            housing_X_constant.values,
            i
        )
        for i in range(housing_X_constant.shape[1])
    ]
})

print("\nHOUSING VIF")
print(housing_vif)

# 11. CHECK OUTLIERS AND INFLUENTIAL OBSERVATIONS
housing_ols = sm.OLS(
    y_housing,
    housing_X_constant
).fit()

housing_influence = OLSInfluence(
    housing_ols
)

housing_diagnostics = pd.DataFrame({
    "Standardized_Residual":
        housing_influence.resid_studentized_internal,

    "Leverage":
        housing_influence.hat_matrix_diag,

    "Cooks_Distance":
        housing_influence.cooks_distance[0]
})

housing_outliers = housing_diagnostics[
    housing_diagnostics["Standardized_Residual"].abs() > 3
]

housing_cooks_threshold = 4 / len(housing_data)

housing_influential = housing_diagnostics[
    housing_diagnostics["Cooks_Distance"]
    > housing_cooks_threshold
]

print("\nPOTENTIAL HOUSING OUTLIERS")
print(housing_outliers)

print("\nPOTENTIALLY INFLUENTIAL HOUSING RECORDS")
print(housing_influential)

# 12. FINAL DIAGNOSTIC REPORT
housing_summary = pd.DataFrame({
    "Metric": [
        "Test R-squared",
        "MAE",
        "RMSE",
        "Shapiro-Wilk P-value",
        "Breusch-Pagan P-value",
        "Maximum Predictor VIF",
        "Potential Outliers",
        "Potential Influential Records"
    ],
    "Value": [
        housing_r2,
        housing_mae,
        housing_rmse,
        housing_shapiro.pvalue,
        housing_bp_results[1],
        housing_vif.loc[
            housing_vif["Feature"] != "const",
            "VIF"
        ].max(),
        len(housing_outliers),
        len(housing_influential)
    ]
})

print("\nFINAL HOUSING REGRESSION DIAGNOSTIC REPORT")
print(housing_summary)

print("\nIndependent challenge completed!")


