import numpy as np
from scipy.stats import norm, ttest_ind

# Q1. Calculate conversion rates for two versions.
# Version A: 80 purchases from 800 visitors.
# Version B: 100 purchases from 800 visitors.
visitors_a = 800
purchases_a = 80

visitors_b = 800
purchases_b = 100

rate_a = purchases_a / visitors_a
rate_b = purchases_b / visitors_b

print("\nConversion Rates")
print("Version A:", rate_a * 100, "%")
print("Version B:", rate_b * 100, "%")

# Q2. Calculate the absolute and relative improvement
# in conversion rate between Version A and Version B.
absolute_improvement = rate_b - rate_a
relative_improvement = (absolute_improvement / rate_a) * 100

print("\nConversion Improvement")
print("Absolute improvement:",absolute_improvement * 100,"percentage points")
print("Relative improvement:", relative_improvement, "%")

# Q3. Perform a two-proportion Z-test for the two versions using the visitor and purchase counts.
pooled_rate = (purchases_a + purchases_b) / (visitors_a + visitors_b)

se = np.sqrt(
    pooled_rate * (1 - pooled_rate) *
    (
        1 / visitors_a +
        1 / visitors_b
    )
)

z_stat = (rate_b - rate_a) / se

p_value = 2 * norm.sf(abs(z_stat))

print("\nQ3 - Two-Proportion Z-Test")

print("Z-statistic:", z_stat)

print("P-value:", p_value)

# Q4. Make a hypothesis-test decision using alpha = 0.05 and the p-value from Q3.
alpha = 0.05

print("\nHypothesis Decision")
if p_value < alpha:
    print("Reject H0.")
else:
    print("Fail to reject H0.")

# Q5. Calculate additional purchases if both versions
# receive 20,000 visitors and their observed conversion rates remain the same.
visitors = 20000

conversions_a = visitors * rate_a
conversions_b = visitors * rate_b
additional_conversions = conversions_b - conversions_a

print("\nAdditional Purchases")
print("Version A:", conversions_a)
print("Version B:", conversions_b)
print("Additional purchases:", additional_conversions)

# Q6. Calculate additional profit when each additional purchase generates ₹400 profit.
profit_per_purchase = 400
additional_profit = (additional_conversions * profit_per_purchase)

print("\nAdditional Profit")
print("Additional profit:", additional_profit)

# Q7. Calculate the 95% confidence interval for the difference between two conversion rates.
se_ci = np.sqrt(
    rate_a * (1 - rate_a) / visitors_a +
    rate_b * (1 - rate_b) / visitors_b
)
difference = rate_b - rate_a
margin = 1.96 * se_ci
lower = difference - margin
upper = difference + margin

print("\nConfidence Interval")
print("Lower bound:", lower)
print("Upper bound:", upper)

# Q8. Simulate two groups of order values and compare
# their average values using an independent T-test.
np.random.seed(20)

order_a = np.random.normal(
    loc=400,
    scale=80,
    size=500
)

order_b = np.random.normal(
    loc=430,
    scale=80,
    size=500
)

stat, p = ttest_ind(
    order_a,
    order_b,
    equal_var=False
)

print("\nAverage Order Value Test")
print("A mean:", order_a.mean())
print("B mean:", order_b.mean())
print("T-statistic:", stat)
print("P-value:", p)

# Q9. Calculate the relative improvement when conversion increases from 4% to 5%.
old_rate = 0.04
new_rate = 0.05

relative_improvement = ((new_rate - old_rate) / old_rate) * 100

print("\nRelative Improvement")

print(relative_improvement, "%")

# Q10. A company tests two versions.
# Version A has 200 purchases from 2,000 visitors.
# Version B has 240 purchases from 2,000 visitors.
# Perform a two-proportion Z-test and report the result.
visitors_a = 2000
purchases_a = 200

visitors_b = 2000
purchases_b = 240

rate_a = purchases_a / visitors_a
rate_b = purchases_b / visitors_b

pooled_rate = (purchases_a + purchases_b) / (visitors_a + visitors_b)

se = np.sqrt(
    pooled_rate * (1 - pooled_rate) *
    (
        1 / visitors_a +
        1 / visitors_b
    )
)

z_stat = (rate_b - rate_a) / se

p_value = 2 * norm.sf(abs(z_stat))

print("\nFinal A/B Test")
print("A conversion:", rate_a * 100, "%")
print("B conversion:", rate_b * 100, "%")
print("Z-statistic:", z_stat)
print("P-value:", p_value)

if p_value < 0.05:
    print("Statistically significant difference.")
else:
    print("No statistically significant difference detected.")
    
# independent challenge
# A company sends two different email campaigns to randomly selected customers.
# Metric	            Campaign A	Campaign B
# Emails delivered	      20,000	  20,000
# Emails opened	          4,000	       4,500
# Purchases	               400      	500
# Profit per purchase  	  ₹500	       ₹500
# The company wants to determine whether Campaign B performs better.
# Your tasks:
# 1. Calculate the email open rate for both campaigns.
# 2. Calculate the purchase conversion rate using delivered emails as the denominator.
# 3. Calculate the absolute and relative improvement in purchase conversion.
# 4. Perform a two-proportion Z-test on purchase conversion.
# 5. Calculate a 95% confidence interval for the difference in conversion rates.
# 6. Determine whether the result is statistically significant at α = 0.05.
# 7. Calculate the additional purchases generated by Campaign B.
# 8. Calculate the estimated additional profit.
# 9. Calculate the percentage increase in purchases.
# 10. Give a business recommendation, considering statistical and practical significance.

import numpy as np
from scipy.stats import norm

# INPUT CAMPAIGN DATA

delivered_a = 20000
opened_a = 4000
purchases_a = 400

delivered_b = 20000
opened_b = 4500
purchases_b = 500

profit_per_purchase = 500

alpha = 0.05

# CALCULATE EMAIL OPEN RATES
open_rate_a = opened_a / delivered_a
open_rate_b = opened_b / delivered_b

print("EMAIL OPEN RATES")
print("Campaign A:", open_rate_a * 100, "%")
print("Campaign B:", open_rate_b * 100, "%")

# CALCULATE PURCHASE CONVERSION RATES
conversion_a = purchases_a / delivered_a
conversion_b = purchases_b / delivered_b

print("\nPURCHASE CONVERSION RATES")
print("Campaign A:", conversion_a * 100, "%")
print("Campaign B:", conversion_b * 100, "%")

# CALCULATE ABSOLUTE AND RELATIVE IMPROVEMENT
absolute_improvement = conversion_b - conversion_a
relative_improvement = (absolute_improvement / conversion_a) * 100

print("\nCONVERSION IMPROVEMENT")
print("Absolute improvement:", absolute_improvement * 100, "percentage points")
print("Relative improvement:", relative_improvement, "%")

# PERFORM TWO-PROPORTION Z-TEST
pooled_rate = (purchases_a + purchases_b) / (delivered_a + delivered_b)
standard_error = np.sqrt(
    pooled_rate * (1 - pooled_rate) *
    (
        1 / delivered_a +
        1 / delivered_b
    )
)
z_statistic = (conversion_b - conversion_a) / standard_error
p_value = 2 * norm.sf(abs(z_statistic))

print("\nTWO-PROPORTION Z-TEST")
print("Z-statistic:", z_statistic)
print("P-value:", p_value)

# CALCULATE 95% CONFIDENCE INTERVAL
se_ci = np.sqrt(
    conversion_a * (1 - conversion_a) / delivered_a +
    conversion_b * (1 - conversion_b) / delivered_b
)

margin = 1.96 * se_ci
lower = absolute_improvement - margin
upper = absolute_improvement + margin

print("\n95% CONFIDENCE INTERVAL")
print("Lower bound:", lower)
print("Upper bound:", upper)
print(
    "Percentage-point interval:",
    lower * 100,
    "to",
    upper * 100
)

# STATISTICAL DECISION
print("\nHYPOTHESIS TEST DECISION")

if p_value < alpha:
    print("Reject H0.")
    print("Evidence of a difference in purchase conversion rates.")
else:
    print("Fail to reject H0.")
    print("Insufficient evidence of a difference in purchase conversion rates.")


# CALCULATE ADDITIONAL PURCHASES
additional_purchases = (purchases_b - purchases_a)

print("\nADDITIONAL PURCHASES")
print(additional_purchases)

# CALCULATE ADDITIONAL PROFIT
additional_profit = (additional_purchases * profit_per_purchase)

print("\nADDITIONAL PROFIT")
print("₹", additional_profit)

# CALCULATE PURCHASE INCREASE AND RECOMMENDATION
purchase_increase = ((purchases_b - purchases_a) / purchases_a) * 100

print("\nPURCHASE INCREASE")
print(purchase_increase, "%")
print("\nBUSINESS RECOMMENDATION")

if p_value < alpha and additional_profit > 0:
    print(
        "Campaign B has a statistically significant "
        "higher purchase conversion rate and generated "
        "additional profit in this experiment."
    )
    print(
        "Consider adopting Campaign B after checking "
        "campaign costs, customer quality, and experiment validity."
    )
elif p_value < alpha:
    print(
        "A statistically significant difference was detected, "
        "but the business impact needs further evaluation."
    )
else:
    print(
        "There is insufficient evidence to conclude that "
        "Campaign B performs better."
    )

print(
    "\nThe recommendation assumes both campaigns were "
    "randomly assigned and the purchase tracking was reliable."
)


