import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

base_dir = Path("12-end-to-end-analysis/day-20/outputs")
chart_dir = base_dir / "charts"
chart_dir.mkdir(parents=True, exist_ok=True)

monthly = pd.read_csv(base_dir / "monthly_revenue.csv")
products = pd.read_csv(base_dir / "top_products.csv")
countries = pd.read_csv(base_dir / "country_performance.csv")
customers = pd.read_csv(base_dir / "customer_summary.csv")
stats = pd.read_csv(base_dir / "descriptive_statistics.csv")

monthly = monthly.sort_values("Month")
products = products.head(10).sort_values("NetRevenue")
countries = countries.head(10).sort_values("NetRevenue")

plt.figure(figsize=(10, 5))
plt.plot(monthly["Month"], monthly["NetRevenue"], marker="o")
plt.title("Monthly Net Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig(chart_dir / "monthly_revenue.png")
plt.close()

plt.figure(figsize=(10, 6))
plt.barh(products["Description"], products["NetRevenue"])
plt.title("Top 10 Products by Net Revenue")
plt.xlabel("Net Revenue")
plt.tight_layout()
plt.savefig(chart_dir / "top_products.png")
plt.close()

plt.figure(figsize=(10, 6))
plt.barh(countries["Country"], countries["NetRevenue"])
plt.title("Top 10 Countries by Net Revenue")
plt.xlabel("Net Revenue")
plt.tight_layout()
plt.savefig(chart_dir / "country_performance.png")
plt.close()

df = pd.read_csv(base_dir / "cleaned_transactions.csv")
df["Revenue"] = pd.to_numeric(df["Revenue"], errors="coerce")

plt.figure(figsize=(10, 5))
plt.hist(df["Revenue"].dropna(), bins=50, edgecolor="black")
plt.title("Transaction Revenue Distribution")
plt.xlabel("Revenue")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig(chart_dir / "revenue_distribution.png")
plt.close()

customer_types = pd.Series({
    "Repeat Customers": customers["IsRepeatCustomer"].sum(),
    "One-time Customers": (~customers["IsRepeatCustomer"]).sum()
})

plt.figure(figsize=(7, 5))
plt.bar(customer_types.index, customer_types.values)
plt.title("Repeat vs One-time Customers")
plt.ylabel("Number of Customers")
plt.tight_layout()
plt.savefig(chart_dir / "customer_purchase_pattern.png")
plt.close()

print("VISUALIZATIONS CREATED")
for file in sorted(chart_dir.glob("*.png")):
    print(file.name)

print("\nKEY METRICS")
print("Highest monthly revenue:", monthly.loc[monthly["NetRevenue"].idxmax(), "Month"])
print("Highest revenue country:", countries.iloc[-1]["Country"])
print("Top revenue product:", products.iloc[-1]["Description"])
print("Repeat customer rate:",
      round(customers["IsRepeatCustomer"].mean() * 100, 2), "%")

print("\nAll charts saved in:", chart_dir)

# independent challenge
# Scenario: A technology store wants a simple visual report showing monthly revenue and 
# product performance.

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

base_dir = Path("12-end-to-end-analysis/day-20/outputs")
chart_dir = base_dir / "charts"
chart_dir.mkdir(parents=True, exist_ok=True)

data = {
    "Month": [
        "January", "January", "February",
        "February", "March", "March"
    ],
    "Product": [
        "Laptop", "Mouse", "Laptop",
        "Keyboard", "Monitor", "Mouse"
    ],
    "Quantity": [2, 10, 1, 5, 2, 8],
    "UnitPrice": [50000, 500, 50000, 1500, 12000, 500]
}

df = pd.DataFrame(data)
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

monthly = df.groupby("Month")["Revenue"].sum()
products = df.groupby("Product")["Revenue"].sum().sort_values()

plt.figure(figsize=(8, 5))
monthly.plot(kind="line", marker="o")
plt.title("Monthly Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig(chart_dir / "challenge_monthly_revenue.png")
plt.close()

plt.figure(figsize=(8, 5))
products.plot(kind="barh")
plt.title("Product Revenue")
plt.xlabel("Revenue")
plt.tight_layout()
plt.savefig("challenge_product_revenue.png")
plt.close()

print("Monthly Revenue:")
print(monthly)

print("\nProduct Revenue:")
print(products)

print("\nTotal Revenue:", df["Revenue"].sum())
print("Best Product:", products.idxmax())


