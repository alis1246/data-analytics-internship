import pandas as pd

df = pd.read_csv("datasets/raw/sales_analysis.csv")

# Q1. Create a pivot table showing total Revenue by City.
print("\nTotal Revenue by City")

city_pivot = pd.pivot_table(
    df,
    values="Revenue",
    index="City",
    aggfunc="sum"
)
print(city_pivot)

# Q2. Create a pivot table showing average Revenue by Category.

print("\nAverage Revenue by Category")

category_pivot = pd.pivot_table(
    df,
    values="Revenue",
    index="Category",
    aggfunc="mean"
)
print(category_pivot)

# Q3. Create a pivot table showing total Revenue for each Product across different Cities.

print("\nProduct Revenue by City")

product_city_pivot = pd.pivot_table(
    df,
    values="Revenue",
    index="Product",
    columns="City",
    aggfunc="sum"
)
print(product_city_pivot)


# Q4. Create a pivot table showing total Quantity sold for each Product across different Cities.
print("\nProduct Quantity by City")

quantity_pivot = pd.pivot_table(
    df,
    values="Quantity",
    index="Product",
    columns="City",
    aggfunc="sum"
)
print(quantity_pivot)

# Q5. Create a pivot table showing total Revenue and total Quantity for each Category.
print("\nRevenue and Quantity by Category")

category_summary = pd.pivot_table(
    df,
    values=["Revenue", "Quantity"],
    index="Category",
    aggfunc="sum"
)
print(category_summary)

# Q6. Create a pivot table showing the sum and mean of Revenue for every City.
print("\nMultiple Aggregations by City")

city_summary = pd.pivot_table(
    df,
    values="Revenue",
    index="City",
    aggfunc=["sum", "mean"]
)
print(city_summary)

# Q7. Create a pivot table showing total Revenue by Product and City. Replace missing combinations with 0.
print("\nPivot Table with Fill Value")

filled_pivot = pd.pivot_table(
    df,
    values="Revenue",
    index="Product",
    columns="City",
    aggfunc="sum",
    fill_value=0
)
print(filled_pivot)

# Q8. Create a pivot table showing Revenue by Product and City. Include row and column grand totals.
print("\nPivot Table with Grand Totals")

grand_total_pivot = pd.pivot_table(
    df,
    values="Revenue",
    index="Product",
    columns="City",
    aggfunc="sum",
    fill_value=0,
    margins=True,
    margins_name="Grand Total"
)
print(grand_total_pivot)

# Q9. Create a pivot table with Category and Product as row indexes and City as columns.
# Calculate total Revenue.
print("\nMulti-Level Pivot Table")

multi_level_pivot = pd.pivot_table(
    df,
    values="Revenue",
    index=["Category", "Product"],
    columns="City",
    aggfunc="sum",
    fill_value=0
)
print(multi_level_pivot)

# Q10. Create a business summary showing:
# Total Revenue, Average Revenue and Total Quantity for each City and Category.
# Export the result as a CSV file.
print("\nBusiness Performance Pivot Table")

business_summary = pd.pivot_table(
    df,
    values=["Revenue", "Quantity"],
    index=["City", "Category"],
    aggfunc={
        "Revenue": ["sum", "mean"],
        "Quantity": "sum"
    },
    fill_value=0
)

print(business_summary)

business_summary.to_csv(
    "datasets/processed/business_pivot_summary.csv"
)

print("\nPivot table exported successfully.")

# independent challenge
# Use sales_analysis.csv.
# Your requirements:
# 1. Create a pivot table showing total revenue by Product and City.
# 2. Create a pivot table showing total Quantity by Category and City.
# 3. Calculate average Revenue for each Product in every City.
# 4. Create a pivot table showing Revenue and Quantity by Category.
# 5. Include grand totals in your product-city revenue report.
# 6. Identify the highest-revenue product in each city.
# 7. Identify the highest-revenue category in each city.
# 8. Create a multi-level pivot table using Customer and Product as rows and City as columns.
# 9. Export the product-city revenue report and category performance report as separate CSV files.
# 10. Write a short business interpretation answering:
#     - Which city generates the most revenue?
#     - Which product contributes the most revenue overall?
#     - Which category performs better?
#     - Are there differences in product performance across cities?
# Output directory: datasets/processed/

import os
import pandas as pd

df = pd.read_csv(r"datasets\raw\sales_analysis.csv")

output_dir = "datasets/processed/"
os.makedirs(output_dir, exist_ok=True)

# 1. Pivot table showing total revenue by Product and City
# 5. Include grand totals in your product-city revenue report
rev_product_city = pd.pivot_table(
    df,
    values="Revenue",
    index="Product",
    columns="City",
    aggfunc="sum",
    fill_value=0,
    margins=True,
    margins_name="Total",
)
print("1 & 5. Total Revenue by Product and City (with Grand Totals)")
print(rev_product_city, "\n")

# 2. Pivot table showing total Quantity by Category and City
qty_category_city = pd.pivot_table(
    df,
    values="Quantity",
    index="Category",
    columns="City",
    aggfunc="sum",
    fill_value=0,
)
print("2. Total Quantity by Category and City")
print(qty_category_city, "\n")

# 3. Calculate average Revenue for each Product in every City
avg_rev_product_city = pd.pivot_table(
    df,
    values="Revenue",
    index="Product",
    columns="City",
    aggfunc="mean",
    fill_value=0,
)
print("3. Average Revenue by Product and City")
print(avg_rev_product_city.round(2), "\n")

# 4. Pivot table showing Revenue and Quantity by Category
category_perf = pd.pivot_table(
    df, values=["Revenue", "Quantity"], index="Category", aggfunc="sum"
)
print("4. Revenue and Quantity by Category")
print(category_perf, "\n")

# 6. Identify the highest-revenue product in each city
rev_no_totals = rev_product_city.drop(index="Total", columns="Total")
top_product_per_city = rev_no_totals.idxmax()
print("6. Highest-Revenue Product in Each City")
print(top_product_per_city, "\n")

# 7. Identify the highest-revenue category in each city
rev_category_city = pd.pivot_table(
    df,
    values="Revenue",
    index="Category",
    columns="City",
    aggfunc="sum",
    fill_value=0,
)
top_category_per_city = rev_category_city.idxmax()
print("7. Highest-Revenue Category in Each City")
print(top_category_per_city, "\n")

# 8. Create a multi-level pivot table using Customer and Product as rows and City as columns
multi_level_pivot = pd.pivot_table(
    df,
    values="Revenue",
    index=["Customer", "Product"],
    columns="City",
    aggfunc="sum",
    fill_value=0,
)
print("8. Multi-Level Pivot Table (Customer & Product by City)")
print(multi_level_pivot, "\n")

# 9. Export the product-city revenue report and category performance report as separate CSV files
rev_product_city.to_csv(
    os.path.join(output_dir, "product_city_revenue_report.csv")
)
category_perf.to_csv(
    os.path.join(output_dir, "category_performance_report.csv")
)
print(f"Reports successfully exported to {output_dir}\n")

# 10. Helper prints to answer the business interpretation questions accurately
city_totals = (
    rev_no_totals.sum().sort_values(ascending=False)
)  # Most revenue city
product_totals = (
    rev_no_totals.sum(axis=1).sort_values(ascending=False)
)  # Top product overall
category_totals = category_perf["Revenue"].sort_values(
    ascending=False
)  # Better category

print("10. Summary Metrics for Business Interpretation")
print(f"Top City: {city_totals.index[0]} (${city_totals.iloc[0]:,.2f})")
print(
    f"Top Product Overall: {product_totals.index[0]} (${product_totals.iloc[0]:,.2f})"
)
print(
    f"Top Category: {category_totals.index[0]} (${category_totals.iloc[0]:,.2f})"
)


