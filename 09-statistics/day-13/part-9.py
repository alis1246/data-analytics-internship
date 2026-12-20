import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Q1. Create a population of 1,000 random values  from a normal distribution with mean 50 and SD 10.
# Draw a sample of 100 observations and calculate its sample mean.
rng = np.random.default_rng(42)

population = rng.normal(
    loc=50,
    scale=10,
    size=1000
)

sample = rng.choice(
    population,
    size=100,
    replace=False
)

print("\nSample Mean")
print(sample.mean())

# Q2. Create 500 samples of size 30 from a population of 10,000 normally distributed observations.
# Store and display all 500 sample means.
population = rng.normal(
    loc=100,
    scale=20,
    size=10000
)

sample_means = []

for i in range(500):

    sample = rng.choice(
        population,
        size=30,
        replace=True
    )

    sample_means.append(sample.mean())

print("\nNumber of Sample Means")
print(len(sample_means))

# Q3. Calculate the theoretical standard error for population SD = 25 and sample size = 100.
population_std = 25
sample_size = 100

standard_error = population_std / np.sqrt(sample_size)

print("\nTheoretical Standard Error")
print(standard_error)

# Q4. Calculate standard errors for sample sizes 10, 25, 50, 100 and 500 using population SD = 30.
population_std = 30

for size in [10, 25, 50, 100, 500]:
    se = population_std / np.sqrt(size)
    print(f"Sample size {size}, SE = {se:.4f}")

# Q5. Generate 1,000 sample means using sample size 50. Compare their mean with the population mean.
population = rng.normal(
    loc=200,
    scale=40,
    size=10000
)

sample_means = []

for i in range(1000):

    sample = rng.choice(
        population,
        size=50,
        replace=True
    )

    sample_means.append(sample.mean())

print("\nPopulation vs Sampling Mean")

print("Population mean:", population.mean())
print("Sampling distribution mean:", np.mean(sample_means))

# Q6. Generate a positively skewed population using an exponential distribution. 
# Draw 1,000 samples of size 50 and visualize their sample means.

skewed_population = rng.exponential(
    scale=20,
    size=10000
)

sample_means = []

for i in range(1000):

    sample = rng.choice(
        skewed_population,
        size=50,
        replace=True
    )

    sample_means.append(sample.mean())

plt.figure(figsize=(10, 6))

sns.histplot(
    sample_means,
    bins=40,
    kde=True
)

plt.title("Sample Means from a Skewed Population")
plt.xlabel("Sample Mean")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()

# Q7. Compare sampling distributions for sample sizes 5, 30 and 100 using an exponential population.
# Calculate the standard deviation of each set of means.
population = rng.exponential(
    scale=15,
    size=10000
)

for size in [5, 30, 100]:

    means = []

    for i in range(1000):

        sample = rng.choice(
            population,
            size=size,
            replace=True
        )

        means.append(sample.mean())

    print(
        f"Q7: Sample size {size}, "
        f"Standard deviation of sample means = "
        f"{np.std(means):.4f}"
    )

# Q8. Load the retail dataset and draw 500 random samples of 100 positive-revenue transactions.
# Calculate the average of each sample.
df = pd.read_csv(r"datasets/raw/online_retail.csv", encoding="latin1")

df["Revenue"] = df["Quantity"] * df["UnitPrice"]

revenue = df.loc[df["Revenue"] > 0, "Revenue"].dropna().to_numpy()

sample_means = []

for i in range(500):

    sample = rng.choice(
        revenue,
        size=100,
        replace=True
    )

    sample_means.append(sample.mean())

print("\nRetail Sampling Distribution")

print("Number of sample means:", len(sample_means))
print("Average sample mean:", np.mean(sample_means))

# Q9. Compare observed and theoretical standard error 
# using 1,000 samples of size 200 from the retail data.
population_std = revenue.std(ddof=0)
sample_size = 200

sample_means = []

for i in range(1000):

    sample = rng.choice(
        revenue,
        size=sample_size,
        replace=True
    )

    sample_means.append(sample.mean())

observed_se = np.std(sample_means, ddof=0)

theoretical_se = (population_std / np.sqrt(sample_size))

print("\nStandard Error Comparison")

print("Observed SE:", observed_se)
print("Theoretical SE:", theoretical_se)

# Q10. Generate 1,000 sample means from a skewed population using sample size 100.
# Calculate the percentage of sample means that fall within one theoretical standard error
# of the population mean.
population = rng.exponential(
    scale=20,
    size=10000
)

population_mean = population.mean()
population_std = population.std(ddof=0)

sample_size = 100

theoretical_se = (
    population_std / np.sqrt(sample_size)
)

sample_means = []

for i in range(1000):

    sample = rng.choice(
        population,
        size=sample_size,
        replace=True
    )

    sample_means.append(sample.mean())

sample_means = np.array(sample_means)

within_one_se = (
    (sample_means >= population_mean - theoretical_se) &
    (sample_means <= population_mean + theoretical_se)
)

percentage = within_one_se.mean() * 100

print("\nSample Means Within One Standard Error")

print("Percentage:", percentage)


# independent challenge:
# Demonstrate the Central Limit Theorem using a highly skewed population.
# 1. Generate 20,000 observations using an exponential distribution.
# 2. Calculate the population mean and SD.
# 3. Generate 1,000 samples of size 100.
# 4. Calculate the mean of every sample.
# 5. Compare population mean with the mean of the sampling distribution.
# 6. Compare observed and theoretical standard error.
# 7. Visualize the original population and the sampling distribution.
# 8. Repeat the experiment with sample sizes 10, 30, 100 and 300.

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

rng = np.random.default_rng(42)

# Generate skewed population

population = rng.exponential(
    scale=50,
    size=20000
)

# Calculate population statistics

population_mean = population.mean()

population_std = population.std(ddof=0)

print("\nPOPULATION STATISTICS")

print("Population mean:", population_mean)
print("Population standard deviation:", population_std)

# Generate repeated samples of size 100

sample_size = 100
number_of_samples = 1000

sample_means = []

for i in range(number_of_samples):

    sample = rng.choice(
        population,
        size=sample_size,
        replace=True
    )

    sample_means.append(sample.mean())

sample_means = np.array(sample_means)

# Compare population and sampling means

sampling_mean = sample_means.mean()

print("\nMEAN COMPARISON")

print("Population mean:", population_mean)
print("Sampling distribution mean:", sampling_mean)

# Compare standard errors

theoretical_se = (population_std / np.sqrt(sample_size))

observed_se = sample_means.std(ddof=0)

print("\nSTANDARD ERROR COMPARISON")

print("Theoretical SE:", theoretical_se)
print("Observed SE:", observed_se)

# Visualize original population

plt.figure(figsize=(10, 6))

sns.histplot(
    population,
    bins=80,
    kde=True
)

plt.title("Original Exponential Population")
plt.xlabel("Value")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()

# Visualize sampling distribution

plt.figure(figsize=(10, 6))

sns.histplot(
    sample_means,
    bins=40,
    kde=True
)

plt.axvline(
    population_mean,
    color="red",
    linestyle="--",
    label="Population Mean"
)

plt.title("Sampling Distribution of Sample Means")
plt.xlabel("Sample Mean")
plt.ylabel("Frequency")
plt.legend()
plt.tight_layout()
plt.show()

# Compare different sample sizes

sample_sizes = [10, 30, 100, 300]

results = []

plt.figure(figsize=(12, 6))

for size in sample_sizes:

    current_means = []

    for i in range(1000):

        sample = rng.choice(
            population,
            size=size,
            replace=True
        )

        current_means.append(sample.mean())

    current_means = np.array(current_means)

    results.append({
        "Sample Size": size,
        "Mean of Sample Means": current_means.mean(),
        "Observed SE": current_means.std(ddof=0),
        "Theoretical SE": population_std / np.sqrt(size)
    })

    sns.kdeplot(
        current_means,
        label=f"Sample Size = {size}"
    )

plt.axvline(
    population_mean,
    color="black",
    linestyle="--",
    label="Population Mean"
)

plt.title("CLT: Sampling Distributions at Different Sample Sizes")
plt.xlabel("Sample Mean")
plt.ylabel("Density")
plt.legend()
plt.tight_layout()
plt.show()

# Display comparison table

results_df = pd.DataFrame(results)

print("\nSAMPLE SIZE COMPARISON")

print(results_df.to_string(index=False))

# Final interpretation

print("\nFINAL CLT INTERPRETATION")

print(
    "Original population is positively skewed."
)

print(
    "The distribution of sample means becomes "
    "more concentrated as sample size increases."
)

print(
    "The sample means tend towards a normal distribution "
    "under the Central Limit Theorem."
)

print("\nIndependent CLT challenge completed.")


