import pandas as pd

# Q1. Given a significance level of 0.05, classify each p-value as Reject H0 or Fail to reject H0.
p_values = [0.01, 0.03, 0.05, 0.07, 0.12]
alpha = 0.05

for p in p_values:
    decision = "Reject H0" if p <= alpha else "Fail to reject H0"
    print(p, decision)

# Q2. A company claims its average delivery time is 3 days.
# Write the null and alternative hypotheses for testing
# whether the actual average delivery time is different.
mu = 3
h0 = f"Population mean = {mu} days"
h1 = f"Population mean != {mu} days"

print("H0:", h0)
print("H1:", h1)

# Q3. A business wants to test whether its average revenue
# is greater than ₹10,000. Display the correct hypotheses.
benchmark = 10000

print(f"H0: Population mean <= {benchmark}")
print(f"H1: Population mean > {benchmark}")

# Q4. A researcher uses a p-value of 0.032. Determine the decision at alpha = 0.01, 0.05 and 0.10.
p_value = 0.032

for alpha in [0.01, 0.05, 0.10]:
    decision = "Reject H0" if p_value <= alpha else "Fail to reject H0"
    print(f"Alpha = {alpha}: {decision}")

# Q5. Given the following p-values and alpha = 0.05,
# calculate how many results are statistically significant.
p_values = [0.002, 0.08, 0.04, 0.12, 0.01, 0.06]
significant_count = sum(p <= 0.05 for p in p_values)

print("Significant results:", significant_count)
print("Non-significant results:", len(p_values) - significant_count)

# Q6. A test has a Type II error probability of 0.25. Calculate its statistical power.
beta = 0.25
power = 1 - beta

print("Statistical power:", power)

# Q7. Classify the following decisions:
# H0 is true and we reject it.
# H0 is false and we fail to reject it.
cases = [
    ("H0 true", "Reject H0"),
    ("H0 false", "Fail to reject H0")
]

for reality, decision in cases:

    if reality == "H0 true" and decision == "Reject H0":
        result = "Type I Error"
    elif reality == "H0 false" and decision == "Fail to reject H0":
        result = "Type II Error"
    else:
        result = "Correct Decision"

    print(reality, "|", decision, "|", result)

# Q8. A company conducts five independent tests.
# Find the number of significant results using alpha = 0.05.
results = pd.DataFrame({
    "Test": ["A", "B", "C", "D", "E"],
    "P_Value": [0.01, 0.06, 0.03, 0.20, 0.04]
})

results["Significant"] = results["P_Value"] <= 0.05

print(results)
print("Significant tests:", results["Significant"].sum())

# Q9. Compare two p-values using alpha = 0.05.
# Identify which result provides stronger evidence against H0.
# Remember: a smaller p-value means stronger evidence against H0,
# but does not necessarily mean a larger practical effect.
p1 = 0.008
p2 = 0.035

print("First p-value:", p1)
print("Second p-value:", p2)

if p1 < p2:
    print("First result provides stronger evidence against H0.")
else:
    print("Second result provides stronger evidence against H0.")

# Q10. A business performs three tests.
# Create a report containing p-value, alpha and decision for each test.
report = pd.DataFrame({
    "Business_Test": [
        "Revenue improvement",
        "Delivery time reduction",
        "Customer satisfaction change"
    ],
    "P_Value": [0.015, 0.090, 0.045]
})

alpha = 0.05
report["Alpha"] = alpha

report["Decision"] = report["P_Value"].apply(
    lambda p: "Reject H0" if p <= alpha
    else "Fail to reject H0"
)

print(report)

# independent challenge
# An e-commerce company claims that its average order value is ₹500.
# A sample analysis has produced the following hypothetical p-values under a two-tailed test:
# - Test A: 0.018
# - Test B: 0.072
# - Test C: 0.004
# Your task is to build a Python report that:
# 1. Stores the three test results.
# 2. Uses a significance level of 0.05.
# 3. Identifies whether each result is statistically significant.
# 4. Displays the appropriate hypothesis-testing decision.
# 5. Calculates the number and percentage of significant results.
# 6. Prints a short business interpretation.

import pandas as pd

# Store hypothetical test results
report = pd.DataFrame({
    "Test": ["Test A", "Test B", "Test C"],
    "P_Value": [0.018, 0.072, 0.004]
})

# Set significance level
alpha = 0.05

# Determine statistical significance
report["Significant"] = report["P_Value"] <= alpha

# Make hypothesis-testing decisions
report["Decision"] = report["Significant"].apply(
    lambda result: "Reject H0" if result
    else "Fail to reject H0"
)

# Calculate summary statistics
total_tests = len(report)
significant_tests = report["Significant"].sum()
significant_percentage = (significant_tests / total_tests) * 100

# Display report
print("\nHYPOTHESIS TESTING REPORT")

print(report)

print("\nSUMMARY")

print("Total tests:", total_tests)
print("Significant tests:", significant_tests)
print("Non-significant tests:", total_tests - significant_tests)

print(
    f"Significant result percentage: "
    f"{significant_percentage:.2f}%"
)

# Business interpretation
print("\nBUSINESS INTERPRETATION")

if significant_tests > 0:
    print(
        "Some tests provide sufficient statistical evidence "
        "to reject the null hypothesis at the 5% level."
    )
else:
    print(
        "None of the tests provide sufficient statistical "
        "evidence to reject the null hypothesis."
    )

print(
    "Further investigation is required before making "
    "business decisions about average order value."
)


