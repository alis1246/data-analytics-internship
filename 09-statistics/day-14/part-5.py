from scipy.stats import chisquare, chi2_contingency
import numpy as np
import pandas as pd

# Q1. A store records 50, 30, 20 transactions across
# three categories. Test whether the distribution is equal.
observed = np.array([50, 30, 20])
expected = np.array([100 / 3, 100 / 3, 100 / 3])

stat, p = chisquare(observed, expected)

print("\nEqual distribution test")
print("Chi-square:", stat)
print("P-value:", p)

# Q2. A company expects product sales in the ratio 2:3:5. Observed sales are 40, 60, 100.
# Test whether the observed data follows the expected ratio.
observed = np.array([40, 60, 100])

total = observed.sum()

expected = np.array([0.2, 0.3, 0.5]) * total

stat, p = chisquare(observed, expected)

print("\nExpected sales ratio")
print("Expected:", expected)
print("Chi-square:", stat)
print("P-value:", p)

# Q3. A survey records these results for two groups. Test whether group and response are independent.
table = np.array([
    [45, 55],
    [60, 40]
])

stat, p, dof, expected = chi2_contingency(table)

print("\nGroup and response independence")
print("Chi-square:", stat)
print("P-value:", p)
print("Degrees of freedom:", dof)

# Q4. Calculate expected frequencies manually for a contingency table.
table = pd.DataFrame(
    {
        "Yes": [40, 60],
        "No": [60, 40]
    },
    index=["Group_A", "Group_B"]
)

expected = np.outer(
    table.sum(axis=1),
    table.sum(axis=0)
) / table.to_numpy().sum()

expected_df = pd.DataFrame(
    expected,
    index=table.index,
    columns=table.columns
)

print("\nManual expected frequencies")
print(expected_df)

# Q5. Test whether device type and purchase outcome are associated.
device_table = pd.DataFrame(
    {
        "Purchased": [120, 90, 70],
        "Not_Purchased": [80, 110, 130]
    },
    index=["Mobile", "Desktop", "Tablet"]
)

stat, p, dof, expected = chi2_contingency(device_table)

print("\nDevice and purchase association")
print("Chi-square:", stat)
print("P-value:", p)
print("Degrees of freedom:", dof)

# Q6. Check whether observed frequencies follow an expected 40%, 35%, 25% distribution.
observed = np.array([80, 70, 50])

expected = observed.sum() * np.array([0.40, 0.35, 0.25])

stat, p = chisquare(observed, expected)

print("\nExpected percentage distribution")
print("Expected:", expected)
print("Chi-square:", stat)
print("P-value:", p)

# Q7. Calculate degrees of freedom for a contingency table containing 4 rows and 3 columns.
rows = 4
columns = 3

degrees_of_freedom = (rows - 1) * (columns - 1)

print("\nDegrees of freedom")
print("Degrees of freedom:", degrees_of_freedom)

# Q8. Check whether all expected frequencies in a contingency table are at least 5.
table = np.array([
    [20, 30],
    [25, 25],
    [40, 10]
])

stat, p, dof, expected = chi2_contingency(table)

print("\nExpected frequency assumption")
print("Expected frequencies:")
print(expected)

print("Minimum expected:", expected.min())
print("All expected frequencies >= 5:", (expected >= 5).all())

# Q9. Compare cancellation and non-cancellation counts across three 
# countries using a Chi-square test.
country_status = pd.DataFrame(
    {
        "Cancelled": [30, 20, 10],
        "Not_Cancelled": [170, 180, 190]
    },
    index=["Country_A", "Country_B", "Country_C"]
)

stat, p, dof, expected = chi2_contingency(country_status)

print("\nCountry and cancellation status")
print("Chi-square:", stat)
print("P-value:", p)
print("Degrees of freedom:", dof)

# Q10. Compare the observed distribution with a 50%, 30%, 20% expected distribution.
# Print the test decision using alpha = 0.05.
observed = np.array([100, 60, 40])

expected = observed.sum() * np.array([0.50, 0.30, 0.20])

stat, p = chisquare(observed, expected)

alpha = 0.05

print("\nFinal goodness-of-fit decision")
print("Chi-square:", stat)
print("P-value:", p)

if p < alpha:
    print("Reject H0")
else:
    print("Fail to reject H0")
    
# An e-commerce company wants to determine whether the marketing campaign 
# shown to a customer is associated with their purchase decision.
# The company records:
# Campaign	Purchased	Not Purchased
# Campaign A    150	        100
# Campaign B	120	        130
# Your task:
# 1. Create a contingency table.
# 2. State the null and alternative hypotheses.
# 3. Perform a Chi-Square Test of Independence.
# 4. Calculate expected frequencies.
# 5. Calculate degrees of freedom.
# 6. Check the expected frequency assumption.
# 7. Interpret the p-value at a 5% significance level.
# 8. Explain whether the result establishes causation.

import pandas as pd
from scipy.stats import chi2_contingency

# Create contingency table
campaign_data = pd.DataFrame(
    {
        "Purchased": [150, 120],
        "Not_Purchased": [100, 130]
    },
    index=["Campaign_A", "Campaign_B"]
)

print("CONTINGENCY TABLE")
print(campaign_data)

# Hypotheses
# H0: Campaign and purchase decision are independent.
# H1: Campaign and purchase decision are associated.

# Perform Chi-square test
chi_stat, p_value, dof, expected = chi2_contingency(
    campaign_data
)

# Display expected frequencies
expected_df = pd.DataFrame(
    expected,
    index=campaign_data.index,
    columns=campaign_data.columns
)

print("\nEXPECTED FREQUENCIES")
print(expected_df.round(2))

# Display test results
print("\nCHI-SQUARE TEST RESULTS")

print("Chi-square statistic:", chi_stat)
print("P-value:", p_value)
print("Degrees of freedom:", dof)

# Check expected frequency assumption
print("\nMinimum expected frequency:", expected.min())

if (expected >= 5).all():
    print("Expected frequency assumption is satisfied.")
else:
    print("Expected frequency assumption needs review.")

# 7. Interpret results
alpha = 0.05
print("\nHYPOTHESIS DECISION")

if p_value < alpha:
    print("Reject H0.")
    print("Campaign and purchase decision are associated.")
else:
    print("Fail to reject H0.")
    print("Insufficient evidence of an association.")

# Business interpretation
print("\nBUSINESS INTERPRETATION")

if p_value < alpha:
    print(
        "The purchase rates differ significantly between the "
        "two campaign groups. Further investigation can help "
        "identify the business impact."
    )
else:
    print(
        "The data does not provide sufficient statistical "
        "evidence that purchase decisions differ by campaign."
    )

print(
    "\nA Chi-square association alone does not prove causation. "
    "A properly randomized experiment and sound design are "
    "needed for causal conclusions."
)


