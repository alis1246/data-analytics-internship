import matplotlib.pyplot as plt

# Question 1: Create a basic line chart using months and sales.
months = ["Jan", "Feb", "Mar", "Apr"]
sales = [100, 150, 130, 200]

plt.plot(months, sales)
plt.title("Monthly Sales")
plt.show()

# Question 2: Create a line chart with a title and axis labels.
import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr"]
sales = [100, 150, 130, 200]

fig, ax = plt.subplots()

ax.plot(months, sales)
ax.set_title("Monthly Sales Performance")
ax.set_xlabel("Month")
ax.set_ylabel("Sales")

plt.show()


# Question 3: Change the line color to green.
import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr"]
sales = [100, 150, 130, 200]

plt.plot(months, sales, color="green")
plt.title("Sales Trend")
plt.show()


# Question 4: Add circular markers to a line chart.
import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr"]
sales = [100, 150, 130, 200]

plt.plot(months, sales, marker="o")
plt.title("Sales with Data Points")
plt.show()


# Question 5: Create a dashed line chart.
import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr"]
sales = [100, 150, 130, 200]

plt.plot(months, sales, linestyle="--")
plt.title("Dashed Sales Trend")
plt.show()


# Question 6: Add a legend to identify the data series.
import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr"]
sales = [100, 150, 130, 200]

fig, ax = plt.subplots()

ax.plot(months, sales, label="Sales")
ax.legend()

ax.set_title("Sales Performance")
plt.show()


# Question 7: Add grid lines to improve readability.
import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr"]
sales = [100, 150, 130, 200]

fig, ax = plt.subplots()

ax.plot(months, sales)
ax.grid(True)

ax.set_title("Sales with Grid")
plt.show()


# Question 8: Create a chart with a figure size of 12 by 5 inches.
import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr"]
sales = [100, 150, 130, 200]

fig, ax = plt.subplots(figsize=(12, 5))

ax.plot(months, sales)
ax.set_title("Sales Performance")

plt.show()


# Question 9: Rotate the X-axis labels by 45 degrees.
import matplotlib.pyplot as plt

months = ["January", "February", "March", "April"]
sales = [100, 150, 130, 200]

fig, ax = plt.subplots()

ax.plot(months, sales)
plt.xticks(rotation=45)

ax.set_title("Monthly Sales")
plt.tight_layout()
plt.show()


# Question 10: Create a customized line chart with a title, axis labels, markers, grid, legend and dashed line.
import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr", "May"]
sales = [100, 150, 130, 200, 250]

fig, ax = plt.subplots(figsize=(10, 5))

ax.plot(
    months,
    sales,
    color="purple",
    marker="o",
    linestyle="--",
    linewidth=2,
    label="Monthly Sales"
)

ax.set_title("Monthly Sales Analysis")
ax.set_xlabel("Month")
ax.set_ylabel("Sales")

ax.legend()
ax.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()

# independent challenge
# Create a line chart showing the monthly number of unique invoices in the Online Retail dataset.
# Requirements:
# 1. Load the Online Retail dataset.
# 2. Convert InvoiceDate to datetime.
# 3. Extract the month.
# 4. Calculate the number of unique invoice identifiers for each month.
# 5. Create a line chart.
# 6. Add a title and both axis labels.
# 7. Use markers and a dashed line.
# 8. Add a legend and grid.
# 9. Rotate the X-axis labels.
# 10. Display the chart.

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(r"datasets/raw/online_retail.csv", encoding="latin1")

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
df["Month"] = df["InvoiceDate"].dt.to_period("M")

# unique invoices per month
monthly_orders = (df.groupby("Month")["InvoiceNo"].nunique())

months = monthly_orders.index.astype(str)

fig, ax = plt.subplots(figsize=(12, 6))

ax.plot(
    months,
    monthly_orders.values,
    color="darkgreen",
    marker="o",
    linestyle="--",
    linewidth=2,
    label="Unique Invoices"
)

ax.set_title(
    "Monthly Unique Invoice Count",
    fontsize=15
)

ax.set_xlabel("Month")
ax.set_ylabel("Number of Unique Invoices")

ax.legend()
ax.grid(True, alpha=0.3)

plt.xticks(rotation=45)
plt.tight_layout()

plt.show()


