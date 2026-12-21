import numpy as np
import pandas as pd

from scipy.stats import f_oneway, levene, kruskal
from statsmodels.stats.multicomp import pairwise_tukeyhsd

# Q1. Compare the means of three groups using One-Way ANOVA.
group_a = np.array([20, 22, 24, 23, 21])
group_b = np.array([30, 32, 29, 31, 33])
group_c = np.array([25, 26, 24, 27, 25])

f_stat, p_value = f_oneway(
    group_a,
    group_b,
    group_c
)

print("\nOne-Way ANOVA")
print("F-statistic:", f_stat)
print("P-value:", p_value)

# Q2. Calculate and display the mean of each group, along with the overall mean.
groups = {
    "Group_A": group_a,
    "Group_B": group_b,
    "Group_C": group_c
}

for name, values in groups.items():
    print(name, "Mean:", np.mean(values))

all_values = np.concatenate(list(groups.values()))
print("Overall mean:", np.mean(all_values))

# Q3. Test whether the variances of three groups are approximately equal using Levene's test.
levene_stat, levene_p = levene(
    group_a,
    group_b,
    group_c
)

print("\nLevene's Test")
print("Statistic:", levene_stat)
print("P-value:", levene_p)

# Q4. Perform the Kruskal-Wallis test on the same three groups.
kruskal_stat, kruskal_p = kruskal(
    group_a,
    group_b,
    group_c
)

print("\nKruskal-Wallis Test")
print("Statistic:", kruskal_stat)
print("P-value:", kruskal_p)

# Q5. Perform Tukey HSD to identify which pairs of groups have significantly different means.
values = np.concatenate([
    group_a,
    group_b,
    group_c
])

labels = (
    ["Group_A"] * len(group_a) +
    ["Group_B"] * len(group_b) +
    ["Group_C"] * len(group_c)
)

tukey = pairwise_tukeyhsd(
    endog=values,
    groups=labels,
    alpha=0.05
)

print("\nTukey HSD")
print(tukey)

# Q6. Create a DataFrame containing three groups and calculate their descriptive statistics.
sales_data = pd.DataFrame({
    "Group_A": group_a,
    "Group_B": group_b,
    "Group_C": group_c
})

print("\nGroup Descriptive Statistics")
print(sales_data.describe())

# Q7. Calculate the degrees of freedom for an ANOVA containing 4 groups and 40 observations.
number_of_groups = 4
number_of_observations = 40

df_between = number_of_groups - 1

df_within = number_of_observations - number_of_groups

df_total = number_of_observations - 1

print("\nDegrees of Freedom")
print("Between-group df:", df_between)
print("Within-group df:", df_within)
print("Total df:", df_total)

# Q8. Create three groups with similar means but different variability, 
# then compare their variances.
group_1 = np.array([48, 49, 50, 51, 52])

group_2 = np.array([40, 45, 50, 55, 60])

group_3 = np.array([30, 40, 50, 60, 70])

print("\nGroup Variances")
print("Group 1 variance:", np.var(group_1, ddof=1))
print("Group 2 variance:", np.var(group_2, ddof=1))
print("Group 3 variance:", np.var(group_3, ddof=1))

stat, p = levene(
    group_1,
    group_2,
    group_3
)

print("Levene statistic:", stat)
print("Levene p-value:", p)

# Q9. Compare average sales across three marketing campaigns and interpret the ANOVA result.
campaign_a = np.array([100, 105, 110, 108, 102])
campaign_b = np.array([120, 125, 118, 122, 124])
campaign_c = np.array([115, 117, 113, 119, 116])

f_stat, p_value = f_oneway(
    campaign_a,
    campaign_b,
    campaign_c
)

print("\nMarketing Campaign Comparison")
print("Campaign A mean:", campaign_a.mean())
print("Campaign B mean:", campaign_b.mean())
print("Campaign C mean:", campaign_c.mean())

print("F-statistic:", f_stat)
print("P-value:", p_value)

if p_value < 0.05:
    print("At least one campaign mean differs.")
else:
    print("Insufficient evidence of a difference.")

# Q10. Perform ANOVA and Tukey HSD on four product groups. Identify which pairs differ significantly.
product_a = np.array([20, 22, 21, 23, 24])
product_b = np.array([30, 32, 31, 29, 33])
product_c = np.array([25, 26, 27, 24, 28])
product_d = np.array([40, 42, 39, 41, 43])

product_groups = {
    "Product_A": product_a,
    "Product_B": product_b,
    "Product_C": product_c,
    "Product_D": product_d
}

product_values = np.concatenate(
    list(product_groups.values())
)

product_labels = []

for name, values in product_groups.items():

    product_labels.extend(
        [name] * len(values)
    )

f_stat, p_value = f_oneway(
    *product_groups.values()
)

print("\nFour Product Groups ANOVA")
print("F-statistic:", f_stat)
print("P-value:", p_value)

tukey = pairwise_tukeyhsd(
    endog=product_values,
    groups=product_labels,
    alpha=0.05
)

print("\nPost-Hoc Tukey Results")

print(tukey)

# independent challenge
# An e-commerce company wants to determine whether average delivery time 
# differs across three delivery partners.
# The company collects delivery times in days:
# Partner A	 Partner B	Partner C
#     3	        5	        4
#     4	        6	        5
#     3	        5        	4
#     4	        7	        6
#     5	        6	        5
#     3	        5        	4
# Your task:
# 1. Create three NumPy arrays.
# 2. Calculate the mean delivery time for each partner.
# 3. Perform One-Way ANOVA.
# 4. Interpret the F-statistic and p-value.
# 5. Check equality of variances using Levene's test.
# 6. Perform Tukey HSD if ANOVA is significant.
# 7. Explain which delivery partner appears faster based on the observed means.
# 8. Explain why a statistically significant difference does not automatically mean 
# the difference is commercially important.

import numpy as np
from scipy.stats import f_oneway, levene
from statsmodels.stats.multicomp import pairwise_tukeyhsd

# Create delivery time arrays
partner_a = np.array([3, 4, 3, 4, 5, 3])
partner_b = np.array([5, 6, 5, 7, 6, 5])
partner_c = np.array([4, 5, 4, 6, 5, 4])

# Calculate mean delivery time
print("AVERAGE DELIVERY TIME")
print("Partner A:", partner_a.mean(), "days")
print("Partner B:", partner_b.mean(), "days")
print("Partner C:", partner_c.mean(), "days")

# Perform One-Way ANOVA
f_stat, p_value = f_oneway(
    partner_a,
    partner_b,
    partner_c
)

print("\nANOVA RESULTS")
print("F-statistic:", f_stat)
print("P-value:", p_value)

# 4. Interpret ANOVA result
alpha = 0.05
if p_value < alpha:
    print("\nReject H0.")
    print(
        "There is evidence that at least one delivery "
        "partner has a different mean delivery time."
    )
else:
    print("\nFail to reject H0.")
    print(
        "Insufficient evidence of different mean "
        "delivery times."
    )

# Check equality of variances
levene_stat, levene_p = levene(
    partner_a,
    partner_b,
    partner_c
)

print("\nLEVENE'S TEST")
print("Statistic:", levene_stat)
print("P-value:", levene_p)

# 6. Perform Tukey HSD if ANOVA is significant
if p_value < alpha:
    delivery_values = np.concatenate([
        partner_a,
        partner_b,
        partner_c
    ])
    delivery_labels = (
        ["Partner_A"] * len(partner_a) +
        ["Partner_B"] * len(partner_b) +
        ["Partner_C"] * len(partner_c)
    )
    tukey_result = pairwise_tukeyhsd(
        endog=delivery_values,
        groups=delivery_labels,
        alpha=0.05
    )

    print("\nTUKEY HSD RESULTS")
    print(tukey_result)
else:
    print(
        "\nTukey HSD not performed because the "
        "overall ANOVA was not significant."
    )

# Identify the partner with the lowest observed mean
means = {
    "Partner A": partner_a.mean(),
    "Partner B": partner_b.mean(),
    "Partner C": partner_c.mean()
}

fastest_partner = min(means, key=means.get)
print("\nFASTEST OBSERVED PARTNER")
print(fastest_partner)
print("Mean delivery time:", means[fastest_partner])

# 8. Business interpretation
print("\nBUSINESS INTERPRETATION")

print(
    "The partner with the lowest observed mean delivery "
    "time appears fastest in this sample."
)

print(
    "However, statistical significance alone does not "
    "establish commercial importance."
)

print(
    "The company should also consider delivery costs, "
    "reliability, sample size, and the practical size "
    "of the delivery-time difference."
)


