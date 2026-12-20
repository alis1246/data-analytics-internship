import pandas as pd
import numpy as np

df = pd.read_csv(r"datasets/raw/online_retail.csv", encoding="latin1")

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

print("\nDATASET OVERVIEW")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])
print(df.head())

# Q1. Display the total number of records in the dataset.
print("\nPopulation Size")
print(len(df))

# Q2. Select a random sample of 500 records.
print("\nRandom Sample")

sample_500 = df.sample(n=500, random_state=42)

print(sample_500.head())
print("Sample Size:", len(sample_500))

# Q3. Calculate the mean revenue of the full dataset.
print("\nFull Dataset Mean")
print(df["Revenue"].mean())

# Q4. Calculate the mean revenue of the 500-record sample.
print("\nSample Mean")
print(sample_500["Revenue"].mean())

# Q5. Calculate the difference between the full dataset mean and the sample mean.
print("\nDifference Between Means")

full_mean = df["Revenue"].mean()
sample_mean = sample_500["Revenue"].mean()
print(abs(full_mean - sample_mean))

# Q6. Display all categorical columns and their unique counts.
print("\nCategorical Variables")

categorical_cols = [
    "InvoiceNo",
    "StockCode",
    "Description",
    "CustomerID",
    "Country"
]

for col in categorical_cols:
    print(col, ":", df[col].nunique())

# Q7. Display descriptive statistics for numerical variables.
print("\nNumerical Variable Summary")
print(df[["Quantity", "UnitPrice", "Revenue"]].describe())

# Q8. Select 1000 random records and calculate their average quantity.
print("\nSample Average Quantity")
sample_1000 = df.sample(n=1000, random_state=20)
print(sample_1000["Quantity"].mean())

# Q9. Count the number of unique countries in the dataset.
print("\nUnique Countries")
print(df["Country"].nunique())

# Q10. Create two random samples and compare their average transaction revenue.
print("\nComparing Two Samples")

sample_a = df.sample(n=500, random_state=10)
sample_b = df.sample(n=500, random_state=20)

print("Sample A Mean:", sample_a["Revenue"].mean())
print("Sample B Mean:", sample_b["Revenue"].mean())

# independent challenge
# Using the Online Retail dataset:
# 1. Treat the available dataset as the population for this exercise.
# 2. Select three independent random samples of 1,000 records each.
# 3. Calculate the mean revenue of the population.
# 4. Calculate the mean revenue of each sample.
# 5. Calculate the absolute difference between each sample mean and the population mean.
# 6. Identify five categorical and three numerical variables.
# 7. Write a short interpretation of your results.

import pandas as pd
import numpy as np

df = pd.read_csv(r"datasets/raw/online_retail.csv", encoding="latin1")

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

# 1. Define population
population = df.copy()

population_mean = population["Revenue"].mean()

print("\nPOPULATION ANALYSIS")
print("Population Size:", len(population))
print("Population Mean Revenue:", population_mean)

# 2. Create three random samples
random_states = [10, 20, 30]
sample_means = []

for i, seed in enumerate(random_states, start=1):
    sample = population.sample(
        n=1000,
        random_state=seed
    )
    sample_mean = sample["Revenue"].mean()
    difference = abs(population_mean - sample_mean)
    sample_means.append(sample_mean)
    print(f"\nSAMPLE {i}")
    print("Sample Size:", len(sample))
    print("Sample Mean:", sample_mean)
    print("Difference:", difference)

# 3. Identify categorical variables
categorical_variables = [
    "InvoiceNo",
    "StockCode",
    "Description",
    "CustomerID",
    "Country"
]

print("\nCATEGORICAL VARIABLES")

for variable in categorical_variables:
    print(variable)

# 4. Identify numerical variables
numerical_variables = [
    "Quantity",
    "UnitPrice",
    "Revenue"
]

print("\nNUMERICAL VARIABLES")

for variable in numerical_variables:
    print(variable)

# 5. Final interpretation
print("\nFINAL INTERPRETATION")
print(
    "The population mean describes the average revenue "
    "across all available dataset records."
)
print(
    "The three sample means may differ because each sample "
    "contains different randomly selected observations."
)
print(
    "These differences demonstrate sampling variation. "
    "A representative sample is important when estimating "
    "population characteristics."
)


