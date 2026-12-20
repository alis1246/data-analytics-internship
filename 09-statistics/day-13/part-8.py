import pandas as pd
import numpy as np

# Q1. Load the retail dataset and randomly select
# 500 records. Print the sample size and average revenue.
df_practice = pd.read_csv(r"datasets/raw/online_retail.csv", encoding="latin1")

df_practice["Revenue"] = (df_practice["Quantity"] * df_practice["UnitPrice"])

random_sample = df_practice.sample(n=500, random_state=42)

print("\nRandom Sample")
print("Sample size:", len(random_sample))
print("Average revenue:", random_sample["Revenue"].mean())

# Q2. Select 200 records using systematic sampling. Use a randomly selected starting position.
sample_size = 200

interval = len(df_practice) // sample_size

rng = np.random.default_rng(42)

start = rng.integers(0, interval)

systematic_sample = df_practice.iloc[
    start::interval
].head(sample_size)

print("\nSystematic Sample")
print("Starting position:", start)
print("Sample size:", len(systematic_sample))

# Q3. Create a proportional stratified sample containing
# approximately 5% of records from every country.
stratified_sample = df_practice.groupby("Country").apply(
    lambda group: group.sample(
        n=max(1, round(len(group) * 0.05)),
        random_state=42
    )
).reset_index(level="Country")

print("\nStratified Sample")
print("Sample size:", len(stratified_sample))
print(stratified_sample["Country"].value_counts().head(10))

# Q4. Randomly select two countries as clusters.
# Include every transaction from the selected countries.
available_countries = (df_practice["Country"].dropna().unique())

selected_countries = rng.choice(available_countries, size=2, replace=False)

cluster_sample = df_practice[
    df_practice["Country"].isin(selected_countries)
]

print("\nCluster Sample")
print("Selected countries:", selected_countries)
print("Sample size:", len(cluster_sample))

# Q5. Create a convenience sample using the first 750 records. Compare its average revenue with
# the full dataset average.
convenience_sample = df_practice.head(750)

print("\nConvenience Sample")
print("Population mean:", df_practice["Revenue"].mean())
print("Sample mean:", convenience_sample["Revenue"].mean())

# Q6. Create a purposive sample containing only positive revenue transactions greater than 100.
purposive_sample = df_practice[df_practice["Revenue"] > 100]

print("\nPurposive Sample")
print("Sample size:", len(purposive_sample))
print("Average revenue:", purposive_sample["Revenue"].mean())

# Q7. Draw five independent random samples of 500 records each. Compare their average revenues.
sample_means = []

for seed in range(5):

    sample = df_practice.sample(
        n=500,
        random_state=seed
    )
    
    sample_means.append(sample["Revenue"].mean())

print("\nAverage Revenue Across Five Samples")
print(sample_means)

# Q8. Compare the population country distribution with the country distribution in a random sample
# of 1,000 records.
random_country_sample = df_practice.sample(n=1000, random_state=42)

population_percentages = (
    df_practice["Country"].value_counts(normalize=True) * 100
)

sample_percentages = (
    random_country_sample["Country"].value_counts(normalize=True) * 100
)

country_comparison = pd.DataFrame({
    "Population_Percentage": population_percentages,
    "Sample_Percentage": sample_percentages
}).fillna(0)

print("\nCountry Representation")
print(country_comparison.head(10))

# Q9. Select 10% of records from each country. Calculate the difference between the sample
# mean revenue and population mean revenue.
stratified_10_percent = df_practice.groupby("Country", group_keys=False).apply(
    lambda group: group.sample(
        n=max(1, round(len(group) * 0.10)),
        random_state=42
    )
)

mean_difference = (
    stratified_10_percent["Revenue"].mean()
    - df_practice["Revenue"].mean()
)

print("\nStratified Sample Mean Difference")
print(mean_difference)

# Q10. Create a sample of 1,000 records and compare the mean, median and standard deviation of Revenue
# between the sample and population.
comparison_sample = df_practice.sample(n=1000, random_state=42)

statistics_comparison = pd.DataFrame({
    "Population": [
        df_practice["Revenue"].mean(),
        df_practice["Revenue"].median(),
        df_practice["Revenue"].std()
    ],

    "Sample": [
        comparison_sample["Revenue"].mean(),
        comparison_sample["Revenue"].median(),
        comparison_sample["Revenue"].std()
    ]
}, index=["Mean", "Median", "Standard Deviation"])

print("\nQPopulation vs Sample Statistics")
print(statistics_comparison)

# independent challenge:
# Build a sampling comparison study using the Online Retail dataset.

# 1. Calculate population statistics.
# 2. Draw a simple random sample of 2,000 records.
# 3. Draw a systematic sample of 2,000 records
#    with a random starting position.
# 4. Draw a proportional stratified sample by country.
# 5. Compare the mean, median and standard deviation
#    of revenue across the population and samples.
# 6. Calculate the absolute percentage error in
#    sample mean compared with population mean.
# 7. Identify which sample mean is closest to
#    the population mean.

import pandas as pd
import numpy as np

# Load data

challenge_df = pd.read_csv(r"datasets/raw/online_retail.csv", encoding="latin1")

challenge_df["Revenue"] = (challenge_df["Quantity"] * challenge_df["UnitPrice"])

population_size = len(challenge_df)
sample_size = 2000

# Population statistics

population_mean = challenge_df["Revenue"].mean()
population_median = challenge_df["Revenue"].median()
population_std = challenge_df["Revenue"].std()

# Simple random sample

random_sample = challenge_df.sample(
    n=sample_size,
    random_state=42
)

# Systematic sample

interval = population_size // sample_size

rng = np.random.default_rng(42)

start = rng.integers(0, interval)

systematic_sample = challenge_df.iloc[
    start::interval
].head(sample_size)

# Proportional stratified sample

stratified_sample = challenge_df.groupby(
    "Country",
).apply(
    lambda group: group.sample(
        n=max(1, round(len(group) * sample_size / population_size)),
        random_state=42
    )
).reset_index(level="Country")

# Create comparison table

samples = {
    "Population": challenge_df,
    "Simple Random": random_sample,
    "Systematic": systematic_sample,
    "Stratified": stratified_sample
}

results = []

for sample_name, sample_data in samples.items():

    sample_mean = sample_data["Revenue"].mean()

    sample_median = sample_data["Revenue"].median()

    sample_std = sample_data["Revenue"].std()

    if population_mean != 0:
        percentage_error = (
            abs(sample_mean - population_mean)
            / abs(population_mean)
        ) * 100
    else:
        percentage_error = np.nan

    results.append({
        "Sampling Method": sample_name,
        "Sample Size": len(sample_data),
        "Mean Revenue": sample_mean,
        "Median Revenue": sample_median,
        "Standard Deviation": sample_std,
        "Mean Absolute Percentage Error": percentage_error
    })

comparison = pd.DataFrame(results)

print("\nSAMPLING COMPARISON STUDY")

print(comparison.to_string(index=False))

# Identify the closest sample mean

sample_results = comparison[
    comparison["Sampling Method"] != "Population"
]

best_sample = sample_results.loc[
    sample_results["Mean Absolute Percentage Error"].idxmin()
]

print("\nCLOSEST SAMPLE MEAN")

print("Sampling method:", best_sample["Sampling Method"])

print(
    "Mean absolute percentage error:",
    best_sample["Mean Absolute Percentage Error"]
)

print("\nPopulation mean:", population_mean)

# Final interpretation

print("\nFINAL INTERPRETATION")

for _, row in sample_results.iterrows():

    print(
        f"{row['Sampling Method']}: "
        f"Mean = {row['Mean Revenue']:.2f}, "
        f"Error = {row['Mean Absolute Percentage Error']:.2f}%"
    )

print("\nIndependent sampling challenge completed.")


