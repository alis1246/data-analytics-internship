# Question 1: Create a basic histogram using student marks.
import matplotlib.pyplot as plt

marks = [45, 50, 55, 60, 65, 70, 75, 80, 85, 90]

plt.hist(marks, bins=5)
plt.title("Student Marks Distribution")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()

# Question 2: Create a histogram with 10 bins.
import matplotlib.pyplot as plt

marks = [45, 50, 55, 60, 65, 70, 75, 80, 85, 90]

plt.hist(marks, bins=10, color="steelblue")
plt.title("Marks Distribution")
plt.show()

# Question 3: Customize a histogram with a title, axis labels, edge color and grid.
import matplotlib.pyplot as plt

marks = [45, 50, 55, 60, 65, 70, 75, 80, 85, 90]
fig, ax = plt.subplots()

ax.hist(
    marks,
    bins=5,
    color="orange",
    edgecolor="black"
)

ax.set_title("Student Marks")
ax.set_xlabel("Marks")
ax.set_ylabel("Frequency")
ax.grid(axis="y", alpha=0.3)

plt.show()

# Question 4: Create a density-normalized histogram.
import matplotlib.pyplot as plt

marks = [45, 50, 55, 60, 65, 70, 75, 80, 85, 90]

plt.hist(
    marks,
    bins=5,
    density=True,
    color="green",
    edgecolor="black"
)

plt.title("Marks Density Distribution")
plt.xlabel("Marks")
plt.ylabel("Probability Density")

plt.show()

# Question 5: Create a horizontal histogram.
import matplotlib.pyplot as plt

marks = [45, 50, 55, 60, 65, 70, 75, 80, 85, 90]

plt.hist(
    marks,
    bins=5,
    orientation="horizontal",
    color="purple"
)

plt.title("Horizontal Marks Histogram")
plt.xlabel("Frequency")
plt.ylabel("Marks")

plt.show()

# Question 6: Create a histogram with custom bin boundaries.
import matplotlib.pyplot as plt

sales = [10, 15, 20, 25, 30, 35, 40, 45, 50, 55]
bins = [0, 20, 40, 60]

plt.hist(
    sales,
    bins=bins,
    edgecolor="black"
)

plt.title("Sales Distribution")
plt.xlabel("Sales Range")
plt.ylabel("Frequency")

plt.show()

# Question 7: Create a histogram with transparency.
import matplotlib.pyplot as plt

sales = [10, 15, 20, 25, 30, 35, 40, 45, 50, 55]

plt.hist(
    sales,
    bins=5,
    color="red",
    alpha=0.5,
    edgecolor="black"
)

plt.title("Sales Distribution")
plt.show()

# Question 8: Create two histograms on separate subplots to compare two datasets.
import matplotlib.pyplot as plt

product_a = [10, 20, 25, 30, 35, 40, 45, 50]
product_b = [15, 25, 30, 40, 45, 50, 55, 60]

fig, axes = plt.subplots(1, 2, figsize=(11, 4))

axes[0].hist(product_a, bins=5, color="blue")
axes[0].set_title("Product A Distribution")

axes[1].hist(product_b, bins=5, color="orange")
axes[1].set_title("Product B Distribution")

plt.tight_layout()
plt.show()

# Question 9: Create an overlapping histogram to compare two numerical datasets.
import matplotlib.pyplot as plt

product_a = [10, 20, 25, 30, 35, 40, 45, 50]
product_b = [15, 25, 30, 40, 45, 50, 55, 60]

plt.hist(
    product_a,
    bins=5,
    alpha=0.5,
    label="Product A"
)

plt.hist(
    product_b,
    bins=5,
    alpha=0.5,
    label="Product B"
)

plt.title("Product Distribution Comparison")
plt.xlabel("Values")
plt.ylabel("Frequency")
plt.legend()

plt.show()

# Question 10: Create three histograms using subplots for quantity, unit price and revenue.
import matplotlib.pyplot as plt

quantity = [1, 2, 3, 4, 5, 10, 15, 20]
unit_price = [5, 10, 15, 20, 25, 30, 35, 40]
revenue = [5, 20, 45, 80, 125, 300, 525, 800]

fig, axes = plt.subplots(1, 3, figsize=(14, 4))

axes[0].hist(quantity, bins=5, color="steelblue")
axes[0].set_title("Quantity")

axes[1].hist(unit_price, bins=5, color="orange")
axes[1].set_title("Unit Price")

axes[2].hist(revenue, bins=5, color="green")
axes[2].set_title("Revenue")

for ax in axes:
    ax.set_ylabel("Frequency")

plt.tight_layout()
plt.show()

# independent challenge
# Use the Online Retail dataset.
# Your program must:
# 1. Load the dataset.
# 2. Calculate transaction-line revenue.
# 3. Create a histogram of Quantity using 50 bins.
# 4. Create a histogram of UnitPrice using 50 bins.
# 5. Create a histogram of Revenue using 50 bins.
# 6. Create a density-normalized histogram for Quantity.
# 7. Create a density-normalized histogram for UnitPrice.
# 8. Calculate the mean, median and skewness of all three variables.
# 9. Print an interpretation of each variable's skewness.
# 10. Use appropriate titles, axis labels and grid lines.

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(r"datasets/raw/online_retail.csv", encoding="latin1")

df["Revenue"] = df["Quantity"] * df["UnitPrice"]

variables = {
    "Quantity": df["Quantity"].dropna(),
    "UnitPrice": df["UnitPrice"].dropna(),
    "Revenue": df["Revenue"].dropna()
}

for name, data in variables.items():

    fig, ax = plt.subplots(figsize=(10, 5))

    ax.hist(
        data,
        bins=50,
        color="steelblue",
        edgecolor="black",
        alpha=0.7
    )

    ax.set_title(f"Distribution of {name}")
    ax.set_xlabel(name)
    ax.set_ylabel("Frequency")

    ax.grid(axis="y", alpha=0.3)

    plt.tight_layout()
    plt.show()

for name in ["Quantity", "UnitPrice"]:

    data = variables[name]

    fig, ax = plt.subplots(figsize=(10, 5))

    ax.hist(
        data,
        bins=50,
        density=True,
        color="purple",
        edgecolor="black",
        alpha=0.6
    )

    ax.set_title(f"Density Distribution of {name}")
    ax.set_xlabel(name)
    ax.set_ylabel("Probability Density")

    plt.tight_layout()
    plt.show()

print("\nTRANSACTION DISTRIBUTION ANALYSIS")

for name, data in variables.items():

    mean = data.mean()
    median = data.median()
    skewness = data.skew()

    print(f"\n{name}")

    print("Mean:", mean)
    print("Median:", median)
    print("Skewness:", skewness)

    if skewness > 0.5:
        print("Distribution: Positively skewed")

    elif skewness < -0.5:
        print("Distribution: Negatively skewed")

    else:
        print("Distribution: Approximately symmetric")

