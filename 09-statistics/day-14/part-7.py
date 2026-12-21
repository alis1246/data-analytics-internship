import numpy as np
from scipy.stats import ttest_ind, norm

# Q1. A conversion rate increases from 8% to 10%.
# Calculate the absolute improvement in percentage points.
old_rate = 0.08
new_rate = 0.10

absolute_improvement = (new_rate - old_rate) * 100
print("\nAbsolute Improvement")
print(absolute_improvement, "percentage points")

# Q2. Using the same conversion rates, calculate the relative percentage improvement.
relative_improvement = ((new_rate - old_rate) / old_rate) * 100
print("\nRelative Improvement")
print(relative_improvement, "%")

# Q3. Calculate Cohen's d for two independent groups.
group_a = np.array([10, 12, 11, 13, 12])
group_b = np.array([15, 16, 14, 17, 15])

pooled_std = np.sqrt(
    (
        (len(group_a) - 1) * group_a.var(ddof=1) +
        (len(group_b) - 1) * group_b.var(ddof=1)
    ) / (len(group_a) + len(group_b) - 2)
)

cohens_d = (group_b.mean() - group_a.mean()) / pooled_std
print("\nCohen's D")
print("Cohen's d:", cohens_d)

# Q4. Classify an effect size of 0.65 using the common Cohen's d guidelines.
effect_size = 0.65

if abs(effect_size) < 0.2:
    interpretation = "Negligible"
elif abs(effect_size) < 0.5:
    interpretation = "Small"
elif abs(effect_size) < 0.8:
    interpretation = "Medium"
else:
    interpretation = "Large"

print("\nEffect Size Interpretation")
print(interpretation)

# Q5. A business receives 50,000 monthly visitors. Conversion improves from 5% to 6%.
# Calculate additional conversions.
visitors = 50000
old_rate = 0.05
new_rate = 0.06
old_conversions = visitors * old_rate
new_conversions = visitors * new_rate
additional_conversions = (new_conversions - old_conversions)

print("\nAdditional Conversions")
print("Old conversions:", old_conversions)
print("New conversions:", new_conversions)
print("Additional conversions:", additional_conversions)

# Q6. Calculate additional monthly profit if each additional conversion generates ₹250 profit.
additional_conversions = 50000 * (0.06 - 0.05)
profit_per_conversion = 250
additional_profit = (additional_conversions * profit_per_conversion)

print("\nAdditional Monthly Profit")
print("Additional profit:", additional_profit)

# Q7. Calculate Eta-Squared from between-group sum of squares and total sum of squares.
ss_between = 150
ss_total = 500
eta_squared = ss_between / ss_total

print("\nEta-Squared")
print("Eta-squared:", eta_squared)
print("Explained variation:", eta_squared * 100, "%")

# Q8. Perform an independent T-test and calculate
# Cohen's d to evaluate both statistical significance and effect magnitude.
group_a = np.array([50, 52, 49, 51, 48, 50, 53, 49])
group_b = np.array([52, 54, 51, 53, 50, 52, 55, 51])

stat, p_value = ttest_ind(
    group_a,
    group_b,
    equal_var=False
)

pooled_std = np.sqrt(
    (
        (len(group_a) - 1) * group_a.var(ddof=1) +
        (len(group_b) - 1) * group_b.var(ddof=1)
    ) /
    (len(group_a) + len(group_b) - 2)
)

cohens_d = (
    group_b.mean() - group_a.mean()
) / pooled_std

print("\nStatistical and Practical Significance")
print("P-value:", p_value)
print("Cohen's d:", cohens_d)

# Q9. Calculate the relative improvement when sales increase from ₹200,000 to ₹230,000.
old_sales = 200000
new_sales = 230000
relative_improvement = ((new_sales - old_sales) / old_sales) * 100

print("\nSales Improvement")
print("Absolute increase:", new_sales - old_sales)
print("Relative improvement:", relative_improvement, "%")

# Q10. A two-sided Z-test produces Z = 2.5. Calculate its p-value and make a decision
# using alpha = 0.05.
z_statistic = 2.5
p_value = 2 * norm.sf(abs(z_statistic))
alpha = 0.05

print("\nStatistical Significance")
print("Z-statistic:", z_statistic)
print("P-value:", p_value)

if p_value < alpha:
    print("Reject H0: Statistically significant.")
else:
    print("Fail to reject H0: Not statistically significant.")
    
# independent challenge
# An e-commerce company tested its new checkout system.
# Metric	                        Old System	New System
# Visitors	                          50,000	  50,000
# Purchases	                          5,000        5,300
# Average profit per purchase	      ₹250      	₹250
# The company wants to understand whether the new checkout system provides a meaningful improvement.

# Your tasks:
# 1. Calculate both conversion rates.
# 2. Calculate absolute improvement in percentage points.
# 3. Calculate relative improvement.
# 4. Perform a two-proportion Z-test.
# 5. Determine statistical significance at α = 0.05.
# 6. Calculate additional purchases.
# 7. Calculate estimated additional monthly profit.
# 8. Calculate the number of additional purchases needed to cover an implementation cost of ₹1,00,000.
# 9. Explain whether the improvement is practically significant.
# 10. Give a business recommendation based on the statistical and financial results.

import numpy as np
from scipy.stats import norm

# Business data
old_visitors = 50000
old_purchases = 5000
new_visitors = 50000
new_purchases = 5300
profit_per_purchase = 250
implementation_cost = 100000

# Calculate conversion rates
old_rate = old_purchases / old_visitors
new_rate = new_purchases / new_visitors
print("CONVERSION RATES")
print("Old system:", old_rate * 100, "%")
print("New system:", new_rate * 100, "%")

# Absolute improvement
absolute_improvement = (new_rate - old_rate) * 100
print("\nABSOLUTE IMPROVEMENT")
print(absolute_improvement, "percentage points")

# Relative improvement
relative_improvement = ((new_rate - old_rate) / old_rate) * 100
print("\nRELATIVE IMPROVEMENT")
print(relative_improvement, "%")

# 5. Perform two-proportion Z-test
pooled_rate = (old_purchases + new_purchases) / (old_visitors + new_visitors)
standard_error = np.sqrt(
    pooled_rate * (1 - pooled_rate) *
    (
        1 / old_visitors +
        1 / new_visitors
    )
)

z_statistic = (new_rate - old_rate) / standard_error
p_value = 2 * norm.sf(abs(z_statistic))
alpha = 0.05

print("\nSTATISTICAL TEST")
print("Z-statistic:", z_statistic)
print("P-value:", p_value)

# Statistical decision
if p_value < alpha:
    print("Reject H0.")
    print("The improvement is statistically significant.")
else:
    print("Fail to reject H0.")
    print("Insufficient evidence of an improvement.")

# Calculate additional purchases
additional_purchases = (new_purchases - old_purchases)

print("\nADDITIONAL PURCHASES")
print(additional_purchases)

# Calculate additional profit
additional_profit = (additional_purchases * profit_per_purchase)
print("\nADDITIONAL MONTHLY PROFIT")
print("₹", additional_profit)

# Calculate purchases needed to cover implementation cost
required_additional_purchases = (implementation_cost / profit_per_purchase)
print("\nBREAK-EVEN PURCHASES")
print("Additional purchases needed:", required_additional_purchases)
print("Current additional purchases:", additional_purchases)

# Calculate profit after implementation cost
net_benefit = (additional_profit - implementation_cost)

print("\nNET BENEFIT AFTER IMPLEMENTATION COST")
print("₹", net_benefit)

# 11. Final business recommendation
print("\nBUSINESS RECOMMENDATION")

if p_value < alpha and net_benefit > 0:
    print(
        "The new system shows a statistically significant "
        "improvement and positive estimated net benefit."
    )
    print(
        "Consider rollout after validating the experiment "
        "design, operating costs, and sustainability of results."
    )
elif p_value < alpha and net_benefit <= 0:
    print(
        "The improvement is statistically significant, "
        "but the estimated financial benefit does not "
        "cover implementation cost."
    )
    print(
        "Reconsider implementation cost or improve "
        "the expected business impact."
    )
else:
    print(
        "There is insufficient statistical evidence "
        "of an improvement."
    )
    print(
        "Collect more evidence before making a rollout decision."
    )
    
    
    