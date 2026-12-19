import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(r"datasets/raw/online_retail.csv", encoding="latin1")

df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")
df["UnitPrice"] = pd.to_numeric(df["UnitPrice"], errors="coerce")

df["Revenue"] = df["Quantity"] * df["UnitPrice"]

df = df.dropna(subset=["Quantity", "UnitPrice", "Revenue"])
df = df[
    df["Quantity"].between(-100, 100)
    & df["UnitPrice"].between(0, 500)
]

# Q1. Create a scatter plot of Quantity vs UnitPrice.
import matplotlib.pyplot as plt

plt.figure(figsize=(8, 5))
plt.scatter(df["Quantity"], df["UnitPrice"], alpha=0.4)
plt.xlabel("Quantity")
plt.ylabel("Unit Price")
plt.title("Quantity vs Unit Price")
plt.show()

# Q2. Create a scatter plot of Quantity vs Revenue.
import matplotlib.pyplot as plt

plt.figure(figsize=(8, 5))
plt.scatter(df["Quantity"], df["Revenue"], alpha=0.4)
plt.xlabel("Quantity")
plt.ylabel("Revenue")
plt.title("Quantity vs Revenue")
plt.show()

# Q3. Create a scatter plot of UnitPrice vs Revenue.
import matplotlib.pyplot as plt

plt.figure(figsize=(8, 5))
plt.scatter(df["UnitPrice"], df["Revenue"], alpha=0.4)
plt.xlabel("Unit Price")
plt.ylabel("Revenue")
plt.title("Unit Price vs Revenue")
plt.show()

# Q4. Display the correlation between Quantity and UnitPrice.
import matplotlib.pyplot as plt
import pandas as pd

print(
    "Quantity-UnitPrice correlation:",
    df["Quantity"].corr(df["UnitPrice"])
)

# Q5. Display the correlation between Quantity and Revenue.

print(
    "Quantity-Revenue correlation:",
    df["Quantity"].corr(df["Revenue"])
)


# Q6. Create a scatter plot with green points.
import matplotlib.pyplot as plt

plt.figure(figsize=(8, 5))
plt.scatter(
    df["Quantity"],
    df["UnitPrice"],
    color="green",
    alpha=0.5
)
plt.title("Quantity vs Unit Price")
plt.show()


# Q7. Create a scatter plot with smaller points.
import matplotlib.pyplot as plt

plt.figure(figsize=(8, 5))
plt.scatter(
    df["Quantity"],
    df["UnitPrice"],
    s=10,
    alpha=0.4
)
plt.title("Quantity vs Unit Price")
plt.show()


# Q8. Create a scatter plot using only the first 1000 records.
import matplotlib.pyplot as plt

sample_1000 = df.head(1000)

plt.figure(figsize=(8, 5))
plt.scatter(
    sample_1000["Quantity"],
    sample_1000["UnitPrice"],
    alpha=0.5
)
plt.title("Scatter Plot - First 1000 Records")
plt.show()


# Q9. Create a Seaborn scatter plot using Country as hue.
import matplotlib.pyplot as plt
import seaborn as sns

top_5 = df["Country"].value_counts().head(5).index
country_df = df[df["Country"].isin(top_5)]

sns.scatterplot(
    data=country_df,
    x="Quantity",
    y="UnitPrice",
    hue="Country",
    alpha=0.5
)
plt.title("Quantity vs Unit Price by Country")
plt.show()


# Q10. Create a Seaborn regression plot for Quantity vs UnitPrice.
import matplotlib.pyplot as plt
import seaborn as sns

regression_sample = df.sample(
    n=min(2000, len(df)),
    random_state=42
)

sns.regplot(
    data=regression_sample,
    x="Quantity",
    y="UnitPrice",
    scatter_kws={"alpha": 0.3},
    line_kws={"color": "red"}
)
plt.title("Quantity vs Unit Price Regression Plot")
plt.show()

# independent challenge
# Create a scatter-plot analysis that:
# 1. Loads the Online Retail dataset.
# 2. Calculates Revenue.
# 3. Creates a scatter plot of Quantity vs UnitPrice.
# 4. Creates a scatter plot of Quantity vs Revenue.
# 5. Creates a Seaborn scatter plot using Country as hue for the top five countries by transaction count.
# 6. Calculates and prints the correlation matrix for Quantity, UnitPrice and Revenue.
# 7. Writes three observations based on the charts and correlation values.

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv(r"datasets/raw/online_retail.csv", encoding="latin1")

df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")
df["UnitPrice"] = pd.to_numeric(df["UnitPrice"], errors="coerce")
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

df = df.dropna(
    subset=["Quantity", "UnitPrice", "Revenue", "Country"]
)

df = df[
    df["Quantity"].between(-100, 100)
    & df["UnitPrice"].between(0, 500)
]

plt.figure(figsize=(9, 5))

plt.scatter(
    df["Quantity"],
    df["UnitPrice"],
    alpha=0.3,
    s=15
)

plt.title("Quantity vs Unit Price")
plt.xlabel("Quantity")
plt.ylabel("Unit Price")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()

plt.figure(figsize=(9, 5))

plt.scatter(
    df["Quantity"],
    df["Revenue"],
    alpha=0.3,
    s=15
)

plt.title("Quantity vs Revenue")
plt.xlabel("Quantity")
plt.ylabel("Revenue")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()

top_5 = df["Country"].value_counts().head(5).index
country_df = df[df["Country"].isin(top_5)]

plt.figure(figsize=(10, 6))

sns.scatterplot(
    data=country_df,
    x="Quantity",
    y="UnitPrice",
    hue="Country",
    alpha=0.5
)

plt.title("Quantity vs Unit Price by Top 5 Countries")
plt.tight_layout()
plt.show()

correlation = df[
    ["Quantity", "UnitPrice", "Revenue"]
].corr()

print("\nCorrelation Matrix:")
print(correlation)

print("\nANALYTICAL OBSERVATIONS")

print("""
1. Examine whether Quantity and UnitPrice show a positive,
   negative or weak linear relationship.

2. Examine how Quantity and Revenue move together.
   Remember that Revenue is calculated using Quantity.

3. Compare the country-wise point distributions.
   Look for differences in spread, clusters and unusual points.

Note: Correlation does not prove causation. The dataset includes
different products and transaction types, so interpret results
with business context.
""")


