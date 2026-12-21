import numpy as np
from scipy import stats

# Q1. A sample has mean 120, population mean 100,
# population standard deviation 40 and sample size 64. Calculate the Z-statistic.
sample_mean = 120
population_mean = 100
population_std = 40
n = 64

se = population_std / np.sqrt(n)

z = (sample_mean - population_mean) / se

print("Z-statistic:", z)

# Q2. Calculate the two-tailed p-value for Z = 2.5.
z = 2.5

p_value = 2 * stats.norm.sf(abs(z))

print("P-value:", p_value)

# Q3. A two-tailed Z-test has Z = -2.1. Determine whether to reject H0 at alpha = 0.05.
z = -2.1
alpha = 0.05

p_value = 2 * stats.norm.sf(abs(z))

print("P-value:", p_value)

if p_value <= alpha:
    print("Reject H0")
else:
    print("Fail to reject H0")

# Q4. A company claims that average delivery time is 5 days.
# A sample has mean 4.5 days, known population standard
# deviation 1.5 days and sample size 100.
# Test whether average delivery time is lower.
sample_mean = 4.5
population_mean = 5
population_std = 1.5
n = 100

se = population_std / np.sqrt(n)

z = (sample_mean - population_mean) / se

p_value = stats.norm.cdf(z)

print("Z-statistic:", z)
print("Left-tailed p-value:", p_value)

# Q5. A sample contains 90 successes out of 150 trials.
# Test whether the population proportion differs from 50%.
successes = 90
n = 150

p_hat = successes / n
p0 = 0.50

se = np.sqrt(p0 * (1 - p0) / n)

z = (p_hat - p0) / se

p_value = 2 * stats.norm.sf(abs(z))

print("Observed proportion:", p_hat)
print("Z-statistic:", z)
print("P-value:", p_value)

# Q6. Campaign A has 70 purchases out of 100 visitors.
# Campaign B has 55 purchases out of 100 visitors. Perform a two-proportion Z-test.
success_a = 70
n_a = 100

success_b = 55
n_b = 100

p_a = success_a / n_a
p_b = success_b / n_b

pooled = (success_a + success_b) / (n_a + n_b)

se = np.sqrt(
    pooled * (1 - pooled) * (1 / n_a + 1 / n_b)
)

z = (p_a - p_b) / se

p_value = 2 * stats.norm.sf(abs(z))

print("Campaign A proportion:", p_a)
print("Campaign B proportion:", p_b)
print("Z-statistic:", z)
print("P-value:", p_value)

# Q7. Two independent groups have the following statistics:
# Group A mean = 200, Group B mean = 180. Known population SDs are 50 and 40.
# Sample sizes are 100 and 100. Calculate the two-sample Z-statistic.
mean_a = 200
mean_b = 180

sigma_a = 50
sigma_b = 40

n_a = 100
n_b = 100

se = np.sqrt(
    sigma_a ** 2 / n_a
    + sigma_b ** 2 / n_b
)

z = (mean_a - mean_b) / se

print("Z-statistic:", z)

# Q8. Calculate two-tailed p-values for the following
# Z-statistics and classify them at alpha = 0.05.
z_values = [0.5, 1.5, 1.96, 2.5, 3.2]

for z in z_values:

    p_value = 2 * stats.norm.sf(abs(z))

    decision = (
        "Reject H0" if p_value <= 0.05
        else "Fail to reject H0"
    )

    print(z, p_value, decision)

# Q9. A company wants to compare two conversion rates.
# Calculate the absolute percentage-point difference and relative percentage improvement.
rate_a = 0.60
rate_b = 0.50

difference = rate_a - rate_b

relative_improvement = (
    difference / rate_b
) * 100

print("Percentage-point difference:", difference * 100)
print("Relative improvement:", relative_improvement, "%")

# Q10. Create a Z-test report for three tests.
# Store their Z-statistics, calculate two-tailed p-values
# and make decisions at alpha = 0.05.
z_values = [1.2, 2.4, -3.0]

results = []

for z in z_values:

    p_value = 2 * stats.norm.sf(abs(z))

    decision = (
        "Reject H0" if p_value <= 0.05
        else "Fail to reject H0"
    )

    results.append({
        "Z_Statistic": z,
        "P_Value": p_value,
        "Decision": decision
    })

import pandas as pd

report = pd.DataFrame(results)

print(report)

# independent challenge
# An e-commerce company runs two independent marketing campaigns.
# Metric	Campaign A	Campaign B
# Visitors	    500	        500
# Purchases	    350	        300
# The company wants to know whether the difference in conversion rates is statistically significant.
# Your task
# 1. Calculate both conversion rates.
# 2. Calculate the percentage-point difference.
# 3. Calculate the relative improvement of Campaign A over Campaign B.
# 4. Perform a two-proportion Z-test.
# 5. Calculate the two-tailed p-value.
# 6. Make a decision at α = 0.05.
# 7. Print a business interpretation.

import numpy as np
from scipy import stats

# CAMPAIGN DATA
visitors_a = 500
purchases_a = 350

visitors_b = 500
purchases_b = 300

# CONVERSION RATES
rate_a = purchases_a / visitors_a
rate_b = purchases_b / visitors_b

print("\nCONVERSION RATES")

print("Campaign A:", rate_a * 100, "%")
print("Campaign B:", rate_b * 100, "%")

# PERFORMANCE DIFFERENCE
difference = rate_a - rate_b

relative_improvement = (difference / rate_b) * 100

print("\nPERFORMANCE DIFFERENCE")

print("Percentage-point difference:", difference * 100)

print("Relative improvement:", relative_improvement, "%")

# TWO-PROPORTION Z-TEST
pooled_proportion = (purchases_a + purchases_b) / (visitors_a + visitors_b)

standard_error = np.sqrt(
    pooled_proportion
    * (1 - pooled_proportion)
    * (1 / visitors_a + 1 / visitors_b)
)

z_statistic = (rate_a - rate_b) / standard_error

p_value = 2 * stats.norm.sf(abs(z_statistic))

# HYPOTHESIS TESTING DECISION
alpha = 0.05

print("\nHYPOTHESIS TESTING RESULTS")

print("H0: Campaign A and B have equal conversion rates.")

print("H1: Campaign A and B have different conversion rates.")

print("Z-statistic:", z_statistic)

print("P-value:", p_value)

if p_value <= alpha:

    print("Decision: Reject H0")

    print(
        "There is statistically significant evidence "
        "of a difference in conversion rates."
    )

else:

    print("Decision: Fail to reject H0")

    print(
        "There is insufficient statistical evidence "
        "of a difference in conversion rates."
    )


# --------------------------------------------------
# 6. BUSINESS INTERPRETATION
# --------------------------------------------------

print("\nBUSINESS INTERPRETATION")

print(
    f"Campaign A conversion rate: {rate_a * 100:.2f}%"
)

print(
    f"Campaign B conversion rate: {rate_b * 100:.2f}%"
)

print(
    f"Campaign A has a {difference * 100:.2f} "
    "percentage-point conversion advantage."
)

print(
    f"Relative improvement: {relative_improvement:.2f}%"
)

print(
    "Statistical significance does not automatically "
    "establish profitability or practical importance."
)


