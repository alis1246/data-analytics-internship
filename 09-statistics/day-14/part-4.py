import numpy as np
import pandas as pd
from scipy import stats

# Q1. A sample has mean 110, hypothesized mean 100, standard deviation 20 and sample size 25.
# Calculate the one-sample T-statistic.
mean = 110
mu = 100
std = 20
n = 25

se = std / np.sqrt(n)

t_statistic = (mean - mu) / se

print("T-statistic:", t_statistic)

# Q2. Perform a one-sample T-test using the following
# observations and test whether the mean differs from 50.
data = [45, 48, 52, 51, 49, 53, 47, 50, 54, 51]

result = stats.ttest_1samp(data, popmean=50)

print("T-statistic:", result.statistic)
print("P-value:", result.pvalue)

# Q3. Perform a right-tailed one-sample T-test. Determine whether the average is greater than 100.
data = [105, 110, 108, 112, 107, 115, 109, 111]

result = stats.ttest_1samp(
    data,
    popmean=100,
    alternative="greater"
)

print("T-statistic:", result.statistic)
print("P-value:", result.pvalue)

# Q4. Compare two independent groups using Welch's T-test.
# Group A and Group B contain independent observations.
group_a = [20, 22, 25, 21, 24, 23, 26]
group_b = [28, 30, 27, 32, 29, 31, 33]

result = stats.ttest_ind(
    group_a,
    group_b,
    equal_var=False
)

print("Group A mean:", np.mean(group_a))
print("Group B mean:", np.mean(group_b))
print("T-statistic:", result.statistic)
print("P-value:", result.pvalue)
# Q5. Perform a paired T-test using before-and-after
# productivity measurements of the same employees.
before = [50, 55, 60, 58, 62, 54, 57]
after = [55, 60, 63, 61, 65, 59, 61]

result = stats.ttest_rel(
    after,
    before
)

print("Average before:", np.mean(before))
print("Average after:", np.mean(after))
print("Average difference:", np.mean(np.array(after) - np.array(before)))
print("T-statistic:", result.statistic)
print("P-value:", result.pvalue)

# Q6. Calculate degrees of freedom for a one-sample T-test using 45 observations.
n = 45
degrees_of_freedom = n - 1

print("Degrees of freedom:", degrees_of_freedom)

# Q7. Calculate a 95% confidence interval for a sample
# with mean 200, standard deviation 40 and n = 36.
mean = 200
std = 40
n = 36

se = std / np.sqrt(n)

critical_t = stats.t.ppf(
    0.975,
    n - 1
)

margin = critical_t * se

print("Lower bound:", mean - margin)
print("Upper bound:", mean + margin)

# Q8. Perform independent T-tests for three business groups against each other using Welch's method.
product_a = [100, 110, 105, 115, 108, 112]
product_b = [120, 125, 130, 118, 127, 122]
product_c = [95, 98, 100, 102, 97, 99]

groups = {
    "A vs B": (product_a, product_b),
    "A vs C": (product_a, product_c),
    "B vs C": (product_b, product_c)
}

for comparison, (a, b) in groups.items():

    result = stats.ttest_ind(
        a,
        b,
        equal_var=False
    )

    print(
        comparison,
        "| T:", result.statistic,
        "| P:", result.pvalue
    )

# Q9. Compare paired measurements and calculate each subject's improvement.
before = np.array([40, 45, 50, 55, 60])
after = np.array([45, 48, 55, 60, 65])

improvement = after - before

result = stats.ttest_rel(after, before)

print("Individual improvements:", improvement)
print("Average improvement:", improvement.mean())
print("P-value:", result.pvalue)

# Q10. Create a T-test summary report for three independent business comparisons.
comparisons = {
    "Product A vs B": (
        [100, 110, 105, 115, 108],
        [120, 125, 130, 118, 127]
    ),

    "Product A vs C": (
        [100, 110, 105, 115, 108],
        [95, 98, 100, 102, 97]
    ),

    "Product B vs C": (
        [120, 125, 130, 118, 127],
        [95, 98, 100, 102, 97]
    )
}

results = []

for comparison, (a, b) in comparisons.items():

    result = stats.ttest_ind(
        a,
        b,
        equal_var=False
    )

    decision = (
        "Reject H0" if result.pvalue <= 0.05
        else "Fail to reject H0"
    )

    results.append({
        "Comparison": comparison,
        "T_Statistic": result.statistic,
        "P_Value": result.pvalue,
        "Decision": decision
    })

report = pd.DataFrame(results)

print(report)

# independent challenge
# A company introduces a training programme and wants to determine whether it improves employee productivity.
# The company records the productivity scores of the same 12 employees before and after training.
# Your task:
# 1. Store before-and-after measurements.
# 2. Calculate average productivity before and after training.
# 3. Calculate individual improvements.
# 4. Calculate the average improvement.
# 5. Perform a paired T-test.
# 6. Make a decision at α = 0.05.
# 7. Prepare a business interpretation.

import numpy as np
import pandas as pd
from scipy import stats

# EMPLOYEE PRODUCTIVITY DATA
before = np.array([
    45, 50, 55, 48,
    60, 52, 57, 49,
    54, 58, 51, 56
])

after = np.array([
    50, 54, 60, 53,
    65, 57, 62, 53,
    59, 63, 56, 61
])

# CALCULATE PRODUCTIVITY DIFFERENCES
improvement = after - before

print("\nPRODUCTIVITY ANALYSIS")

print("Average before training:", before.mean())

print("Average after training:", after.mean())

print("Average improvement:", improvement.mean())

# CREATE EMPLOYEE REPORT
employee_report = pd.DataFrame({
    "Employee": range(1, len(before) + 1),
    "Before_Training": before,
    "After_Training": after,
    "Improvement": improvement
})

print("\nEMPLOYEE REPORT")

print(employee_report)

# PERFORM PAIRED T-TEST
result = stats.ttest_rel(
    after,
    before,
    alternative="greater"
)

alpha = 0.05

print("\nPAIRED T-TEST RESULTS")

print("T-statistic:", result.statistic)

print("P-value:", result.pvalue)

# HYPOTHESIS TESTING DECISION
print("\nHYPOTHESES")

print("H0: Mean productivity improvement = 0")

print("H1: Mean productivity improvement > 0")

if result.pvalue <= alpha:
    print("Decision: Reject H0")
    print(
        "There is statistically significant evidence "
        "that productivity improved after training."
    )

else:
    print("Decision: Fail to reject H0")
    print(
        "There is insufficient statistical evidence "
        "that productivity improved after training."
    )

# BUSINESS INTERPRETATION
print("\nBUSINESS INTERPRETATION")

print(
    f"Average productivity increased by "
    f"{improvement.mean():.2f} points."
)

print(
    "The paired T-test evaluates the average difference "
    "between measurements of the same employees."
)

print(
    "Statistical significance does not independently prove "
    "that training caused the improvement. Other factors "
    "may also have contributed."
)


