import numpy as np
import pandas as pd
from scipy import stats

# Q1. A sample has a mean of 200, standard deviation of 40 and sample size of 64.
# Calculate the standard error.
mean = 200
std = 40
n = 64

standard_error = std / np.sqrt(n)

print("Standard Error:", standard_error)

# Q2. Calculate a 95% confidence interval for a sample with mean = 100, 
# standard deviation = 20 and n = 50. Use the t-distribution.
mean = 100
std = 20
n = 50

se = std / np.sqrt(n)

critical_value = stats.t.ppf(
    0.975,
    n - 1
)

margin = critical_value * se

print("Lower bound:", mean - margin)
print("Upper bound:", mean + margin)

# Q3. Calculate 90%, 95% and 99% confidence intervals using the same sample information.
mean = 150
std = 30
n = 100

se = std / np.sqrt(n)

for confidence in [0.90, 0.95, 0.99]:

    alpha = 1 - confidence

    critical = stats.t.ppf(
        1 - alpha / 2,
        n - 1
    )

    margin = critical * se

    print(
        f"{confidence * 100:.0f}% CI: "
        f"({mean - margin:.2f}, {mean + margin:.2f})"
    )

# Q4. Calculate confidence intervals for sample sizes 25, 50, 100 and 200.
# Use mean = 500 and standard deviation = 80.
mean = 500
std = 80

for n in [25, 50, 100, 200]:

    se = std / np.sqrt(n)

    critical = stats.t.ppf(
        0.975,
        n - 1
    )

    margin = critical * se

    print(
        f"n={n} | "
        f"CI=({mean - margin:.2f}, {mean + margin:.2f})"
    )

# Q5. A sample contains 72 successful purchases out of 120 website visitors.
# Calculate the approximate 95% confidence interval for the purchase proportion.
successes = 72
n = 120

p = successes / n

z = stats.norm.ppf(0.975)

se = np.sqrt(p * (1 - p) / n)

margin = z * se

print("Sample proportion:", p)
print("Lower bound:", p - margin)
print("Upper bound:", p + margin)

# Q6. Given a confidence interval of (450, 550), calculate the midpoint and margin of error.
lower = 450
upper = 550

midpoint = (lower + upper) / 2
margin = (upper - lower) / 2

print("Midpoint:", midpoint)
print("Margin of error:", margin)

# Q7. A 95% confidence interval for average delivery time is (2.4, 3.1) days.
# Check whether a claimed mean of 3 days lies inside it.
lower = 2.4
upper = 3.1
claimed_mean = 3

if lower <= claimed_mean <= upper:
    print("Claimed mean lies inside the interval.")
else:
    print("Claimed mean lies outside the interval.")

# Q8. A sample contains 80 customers. 52 customers are satisfied.
# Calculate the 90% confidence interval for the population satisfaction proportion.
satisfied = 52
n = 80

p = satisfied / n

z = stats.norm.ppf(0.95)

se = np.sqrt(p * (1 - p) / n)

margin = z * se

print("90% confidence interval:")
print(p - margin, p + margin)

# Q9. Compare the confidence interval widths for 90%, 95% and 99% confidence levels.
# Use mean = 250, std = 60 and n = 75.
mean = 250
std = 60
n = 75

se = std / np.sqrt(n)

for confidence in [0.90, 0.95, 0.99]:

    alpha = 1 - confidence

    critical = stats.t.ppf(
        1 - alpha / 2,
        n - 1
    )

    margin = critical * se

    width = 2 * margin

    print(
        f"{confidence * 100:.0f}% confidence | "
        f"Interval width: {width:.2f}"
    )

# Q10. Create a confidence interval report for three different business samples.
# Each sample has its own mean, standard deviation and size.
business_data = pd.DataFrame({
    "Business": ["Product A", "Product B", "Product C"],
    "Mean": [250, 400, 350],
    "Std": [40, 60, 50],
    "N": [50, 80, 100]
})

results = []

for _, row in business_data.iterrows():

    mean = row["Mean"]
    std = row["Std"]
    n = int(row["N"])

    se = std / np.sqrt(n)

    critical = stats.t.ppf(
        0.975,
        n - 1
    )

    margin = critical * se

    results.append({
        "Business": row["Business"],
        "Mean": mean,
        "Lower_CI": mean - margin,
        "Upper_CI": mean + margin,
        "Margin_of_Error": margin
    })

report = pd.DataFrame(results)

print(report)

# independent challenge
# An e-commerce company wants to estimate its average transaction revenue and 
# the percentage of transactions originating from the UK.
# You have been given the following sample information:
# - Average transaction revenue: ₹350
# - Standard deviation: ₹90
# - Sample size: 200
# - UK transactions: 130
# Your task is to build a report that:
# 1. Calculates the standard error of the mean.
# 2. Calculates the 90%, 95% and 99% confidence intervals for mean revenue.
# 3. Calculates the 95% confidence interval for the UK transaction proportion.
# 4. Compares the interval widths at different confidence levels.
# 5. Provides a short interpretation of the results.

import numpy as np
import pandas as pd
from scipy import stats

# SAMPLE INFORMATION
mean_revenue = 350
std_revenue = 90

sample_size = 200

uk_transactions = 130

# STANDARD ERROR
standard_error = std_revenue / np.sqrt(sample_size)

print("\nSTANDARD ERROR")

print("Standard error:", standard_error)

# CONFIDENCE INTERVALS FOR MEAN REVENUE
confidence_levels = [0.90, 0.95, 0.99]

mean_results = []

for confidence in confidence_levels:

    alpha = 1 - confidence

    critical = stats.t.ppf(
        1 - alpha / 2,
        sample_size - 1
    )

    margin = critical * standard_error

    lower = mean_revenue - margin
    upper = mean_revenue + margin

    mean_results.append({
        "Confidence_Level": f"{confidence * 100:.0f}%",
        "Lower_Bound": lower,
        "Upper_Bound": upper,
        "Margin_of_Error": margin,
        "Interval_Width": upper - lower
    })

mean_report = pd.DataFrame(mean_results)

print("\nMEAN REVENUE CONFIDENCE INTERVALS")

print(mean_report.round(2))

# CONFIDENCE INTERVAL FOR UK PROPORTION
proportion = uk_transactions / sample_size

z_critical = stats.norm.ppf(0.975)

proportion_se = np.sqrt(
    proportion * (1 - proportion) / sample_size
)

proportion_margin = z_critical * proportion_se

lower_proportion = proportion - proportion_margin

upper_proportion = proportion + proportion_margin

print("\nUK TRANSACTION PROPORTION")

print("Sample proportion:", proportion)

print(
    "95% confidence interval:",
    lower_proportion,
    upper_proportion
)

print(
    "Percentage interval:",
    lower_proportion * 100,
    "%",
    "to",
    upper_proportion * 100,
    "%"
)

# BUSINESS INTERPRETATION
print("\nBUSINESS INTERPRETATION")

print(
    f"Estimated average transaction revenue: "
    f"₹{mean_revenue:.2f}"
)

print(
    "The confidence intervals show how uncertainty "
    "changes with the selected confidence level."
)

print(
    f"Estimated UK transaction proportion: "
    f"{proportion * 100:.2f}%"
)

print(
    "The proportion interval estimates the underlying "
    "transaction-row proportion under the sampling assumptions."
)

print(
    "A higher confidence level produces a wider interval, "
    "while a larger sample generally produces a narrower interval."
)


