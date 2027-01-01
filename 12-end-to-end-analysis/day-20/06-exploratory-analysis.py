import pandas as pd
from pathlib import Path

input_file = Path("12-end-to-end-analysis/day-20/outputs/cleaned_transactions.csv")
output_dir = Path("12-end-to-end-analysis/day-20/outputs")
output_dir.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(input_file)
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"], errors="coerce")
df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")
df["UnitPrice"] = pd.to_numeric(df["UnitPrice"], errors="coerce")
df["Revenue"] = pd.to_numeric(df["Revenue"], errors="coerce")

df = df.dropna(subset=["InvoiceDate", "Quantity", "UnitPrice", "Revenue"])

sales = df[df["Quantity"] > 0].copy()
returns = df[df["Quantity"] < 0].copy()

gross_sales = sales["Revenue"].sum()
return_value = -returns["Revenue"].sum()
net_revenue = df["Revenue"].sum()
invoice_count = sales["InvoiceNo"].nunique()

print("DATA OVERVIEW")
print("Records:", len(df))
print("Columns:", df.columns.tolist())
print("\nMissing values:")
print(df.isna().sum())

print("\nREVENUE SUMMARY")
print(f"Gross sales: {gross_sales:,.2f}")
print(f"Return value: {return_value:,.2f}")
print(f"Net revenue: {net_revenue:,.2f}")
print("Sales invoices:", invoice_count)

monthly = (
    df.assign(Month=df["InvoiceDate"].dt.to_period("M").astype(str))
    .groupby("Month", as_index=False)["Revenue"]
    .sum()
    .rename(columns={"Revenue": "NetRevenue"})
)
monthly["MoMGrowthPct"] = monthly["NetRevenue"].pct_change() * 100
monthly.to_csv(output_dir / "monthly_revenue.csv", index=False)

product_sales = (
    df.dropna(subset=["Description"])
    .groupby("Description", as_index=False)
    .agg(
        NetRevenue=("Revenue", "sum"),
        NetQuantity=("Quantity", "sum")
    )
    .sort_values("NetRevenue", ascending=False)
)
product_sales.head(20).to_csv(output_dir / "top_products.csv", index=False)

country_sales = (
    df.groupby("Country", as_index=False)
    .agg(
        NetRevenue=("Revenue", "sum"),
        NetQuantity=("Quantity", "sum"),
        InvoiceCount=("InvoiceNo", "nunique")
    )
    .sort_values("NetRevenue", ascending=False)
)
country_sales.to_csv(output_dir / "country_performance.csv", index=False)

customer_sales = df.dropna(subset=["CustomerID"]).copy()
customer_net = customer_sales.groupby("CustomerID").agg(
    NetRevenue=("Revenue", "sum")
)
customer_invoices = (
    sales.dropna(subset=["CustomerID"])
    .groupby("CustomerID")["InvoiceNo"]
    .nunique()
)
customer_net["SalesInvoices"] = customer_invoices
customer_net["SalesInvoices"] = customer_net["SalesInvoices"].fillna(0).astype(int)
customer_net["IsRepeatCustomer"] = customer_net["SalesInvoices"] >= 2
customer_net = customer_net.reset_index()
customer_net.to_csv(output_dir / "customer_summary.csv", index=False)

statistics = df[["Quantity", "UnitPrice", "Revenue"]].describe().T
statistics.to_csv(output_dir / "descriptive_statistics.csv")

print("\nTOP 10 PRODUCTS")
print(product_sales.head(10).to_string(index=False))

print("\nTOP 10 COUNTRIES")
print(country_sales.head(10).to_string(index=False))

print("\nCUSTOMER SUMMARY")
print("Identifiable customers:", customer_net["CustomerID"].nunique())
print("Repeat customers:", customer_net["IsRepeatCustomer"].sum())

print("\nMONTHLY REVENUE")
print(monthly.to_string(index=False))

print("\nDESCRIPTIVE STATISTICS")
print(statistics)

print("\nAnalysis files saved in:", output_dir)

# independent challenge
# Scenario: A small technology retailer wants to understand its product performance. 
# Analyze the sample transactions, calculate revenue, identify the best-performing product, 
# and summarize monthly sales.

import pandas as pd

data = {
    "Date": [
        "2026-01-05", "2026-01-12", "2026-01-18",
        "2026-02-03", "2026-02-10", "2026-02-15",
        "2026-03-02", "2026-03-09", "2026-03-20"
    ],
    "Product": [
        "Laptop", "Mouse", "Keyboard",
        "Laptop", "Mouse", "Monitor",
        "Keyboard", "Laptop", "Monitor"
    ],
    "Quantity": [2, 5, 3, 1, 8, 2, 4, 2, 1],
    "UnitPrice": [50000, 500, 1500, 50000, 500, 12000, 1500, 50000, 12000]
}

df = pd.DataFrame(data)
df["Date"] = pd.to_datetime(df["Date"])
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

product_summary = (
    df.groupby("Product", as_index=False)
    .agg(
        UnitsSold=("Quantity", "sum"),
        TotalRevenue=("Revenue", "sum")
    )
    .sort_values("TotalRevenue", ascending=False)
)

df["Month"] = df["Date"].dt.to_period("M").astype(str)

monthly_summary = (
    df.groupby("Month", as_index=False)["Revenue"]
    .sum()
    .rename(columns={"Revenue": "TotalRevenue"})
)

print("PRODUCT PERFORMANCE")
print(product_summary.to_string(index=False))

print("\nMONTHLY PERFORMANCE")
print(monthly_summary.to_string(index=False))

print("\nOVERALL SUMMARY")
print("Total revenue:", df["Revenue"].sum())
print("Total units sold:", df["Quantity"].sum())
print("Best-performing product:", product_summary.iloc[0]["Product"])
print("Average transaction revenue:", df["Revenue"].mean())


