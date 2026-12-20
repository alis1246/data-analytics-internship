
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import norm, normaltest

# LOAD DATASET
df = pd.read_csv(r"datasets/raw/online_retail.csv", encoding="latin1")

df["Revenue"] = df["Quantity"] * df["UnitPrice"]
revenue_data = df.loc[df["Revenue"] > 0, "Revenue"].dropna()

# Q1. What is a normal distribution?
# Answer: A symmetric, bell-shaped continuous probability distribution centred around its mean.

# Q2. What are the mean, median and mode relationship in a perfectly normal distribution?
# Answer: Mean = Median = Mode.

# Q3. What percentage of observations lie within one standard deviation of the mean?
# Answer: Approximately 68%.

print("Q3:", 68)

# Q4. What percentage lies within two standard deviations?
# Answer: Approximately 95%.

print("Q4:", 95)

# Q5. What percentage lies within three standard deviations?
# Answer: Approximately 99.7%.

print("Q5:", 99.7)

# Q6. A dataset has mean 50 and standard deviation 5.
# Calculate the range within one standard deviation.

mean = 50
std = 5

lower = mean - std
upper = mean + std

print("Q6:", lower, "to", upper)

# Q7. A dataset has mean 100 and standard deviation 10.
# Calculate the range within two standard deviations.

mean = 100
std = 10

lower = mean - 2 * std
upper = mean + 2 * std

print("Q7:", lower, "to", upper)

# Q8. Calculate the probability of a value being below 60 when mean = 50 and standard deviation = 10.

probability = norm.cdf(60, loc=50, scale=10)

print("Q8:", probability)

# Q9. Calculate the probability of a value falling between 40 and 60 when mean = 50 and SD = 10.

lower_probability = norm.cdf(40, loc=50, scale=10)
upper_probability = norm.cdf(60, loc=50, scale=10)

probability = upper_probability - lower_probability

print("Q9:", probability)

# Q10. What does a p-value below 0.05 indicate in a normality test?
# Answer: Evidence against the null hypothesis of normality.

p_value = 0.02

if p_value < 0.05:
    print("Q10: Reject the normality null hypothesis.")
else:
    print("Q10: Insufficient evidence to reject normality.")


# independent challenge:
# Generate 10,000 random observations from a normal distribution
# with mean 100 and standard deviation 15.

# Calculate the mean and standard deviation.
# Calculate the percentage of observations within
# one, two and three standard deviations.
# Visualize the distribution.

np.random.seed(42)

generated_data = np.random.normal(
    loc=100,
    scale=15,
    size=10000
)

generated_mean = generated_data.mean()
generated_std = generated_data.std()

print("\nINDEPENDENT CHALLENGE")

print("Generated mean:", generated_mean)
print("Generated standard deviation:", generated_std)

for multiplier in [1, 2, 3]:

    lower = generated_mean - multiplier * generated_std
    upper = generated_mean + multiplier * generated_std

    percentage = (
        (generated_data >= lower) &
        (generated_data <= upper)
    ).mean() * 100

    print(
        f"Within {multiplier} SD: {percentage:.2f}%"
    )

plt.figure(figsize=(10, 6))

sns.histplot(
    generated_data,
    bins=50,
    kde=True,
    stat="density"
)

plt.title("Generated Normal Distribution")
plt.xlabel("Value")
plt.ylabel("Density")
plt.tight_layout()
plt.show()
