import pandas as pd
from pathlib import Path

base_dir = Path("12-end-to-end-analysis/day-20/outputs")
report_dir = Path("12-end-to-end-analysis/day-20/reports")
report_dir.mkdir(parents=True, exist_ok=True)

monthly = pd.read_csv(base_dir / "monthly_revenue.csv")
products = pd.read_csv(base_dir / "top_products.csv")
countries = pd.read_csv(base_dir / "country_performance.csv")
customers = pd.read_csv(base_dir / "customer_summary.csv")

monthly = monthly.sort_values("Month")
products = products.sort_values("NetRevenue", ascending=False)
countries = countries.sort_values("NetRevenue", ascending=False)

best_month = monthly.loc[monthly["NetRevenue"].idxmax()]
worst_month = monthly.loc[monthly["NetRevenue"].idxmin()]
best_product = products.iloc[0]
best_country = countries.iloc[0]

customer_count = customers["CustomerID"].nunique()
repeat_count = customers["IsRepeatCustomer"].sum()
repeat_rate = repeat_count / customer_count * 100 if customer_count else 0

first_revenue = monthly.iloc[0]["NetRevenue"]
last_revenue = monthly.iloc[-1]["NetRevenue"]

if first_revenue != 0:
    overall_change = ((last_revenue - first_revenue) / abs(first_revenue)) * 100
else:
    overall_change = None

if overall_change is None:
    trend_statement = "Overall percentage change could not be calculated because the first month's revenue was zero."
elif overall_change > 0:
    trend_statement = f"Revenue increased by {overall_change:.2f}% from the first to the last month."
elif overall_change < 0:
    trend_statement = f"Revenue decreased by {abs(overall_change):.2f}% from the first to the last month."
else:
    trend_statement = "Revenue was unchanged between the first and last months."

summary = f"""
# Executive Summary
## Online Retail Performance Analysis

### Business Objective

Evaluate historical retail performance and identify opportunities
to improve revenue, product performance and customer retention.

### Key Findings

1. **Revenue trend:** {trend_statement}

2. **Monthly performance:** {best_month['Month']} was the
highest-revenue month ({best_month['NetRevenue']:,.2f}),
while {worst_month['Month']} was the lowest
({worst_month['NetRevenue']:,.2f}).

3. **Product performance:** {best_product['Description']}
generated the highest net revenue
({best_product['NetRevenue']:,.2f}).

4. **Geographic performance:** {best_country['Country']}
generated the highest net revenue
({best_country['NetRevenue']:,.2f}).

5. **Customer behavior:** {repeat_count} out of
{customer_count} identifiable customers made repeat purchases.
The repeat customer rate was {repeat_rate:.2f}%.

### Recommended Actions

- Investigate the causes of lower-performing revenue periods.
- Review inventory availability for high-performing products.
- Evaluate opportunities in the strongest geographic markets.
- Develop retention strategies for one-time purchasers.

### Important Limitations

- Customer analysis excludes transactions without identifiable CustomerIDs.
- Revenue is not profit because cost information is unavailable.
- Historical performance does not guarantee future results.
- The findings describe associations and patterns, not proven causes.

### Conclusion

The analysis provides an overview of historical retail performance.
Management should investigate the underlying drivers of these findings
before making operational or strategic changes.
"""

output_file = report_dir / "executive-summary.md"
output_file.write_text(summary, encoding="utf-8")

print(summary)
print("\nExecutive summary saved:", output_file)

# independent challenge
# Scenario: A technology retailer wants a short executive summary based on its 
# quarterly performance.

import pandas as pd
from pathlib import Path

base_dir = Path("12-end-to-end-analysis/day-20/outputs")
report_dir = Path("12-end-to-end-analysis/day-20/reports")
report_dir.mkdir(parents=True, exist_ok=True)

data = {
    "Quarter": ["Q1", "Q2", "Q3", "Q4"],
    "Revenue": [200000, 240000, 220000, 300000]
}

product_data = {
    "Product": ["Laptop", "Mouse", "Monitor"],
    "Revenue": [450000, 30000, 280000]
}

quarterly = pd.DataFrame(data)
products = pd.DataFrame(product_data)

best_quarter = quarterly.loc[quarterly["Revenue"].idxmax()]
worst_quarter = quarterly.loc[quarterly["Revenue"].idxmin()]
best_product = products.loc[products["Revenue"].idxmax()]

total_revenue = quarterly["Revenue"].sum()
growth = (
    (quarterly.iloc[-1]["Revenue"] - quarterly.iloc[0]["Revenue"])
    / quarterly.iloc[0]["Revenue"]
) * 100

summary = f"""
# Executive Summary
## Technology Retail Performance

### Overall Performance

Total annual revenue: {total_revenue:,.2f}

Revenue growth from Q1 to Q4: {growth:.2f}%

### Key Findings

- Best-performing quarter: {best_quarter['Quarter']}
- Lowest-performing quarter: {worst_quarter['Quarter']}
- Highest-revenue product: {best_product['Product']}
- Product revenue: {best_product['Revenue']:,.2f}

### Recommendations

1. Investigate the factors behind Q4's strong performance.
2. Maintain sufficient inventory for high-revenue products.
3. Investigate the weaker-performing quarter.
4. Monitor revenue trends regularly.

### Limitations

The analysis contains only quarterly revenue and product revenue.
It does not include costs, profit margins or customer information.
"""

output_file = Path(report_dir / "challenge-executive-summary.md")
output_file.write_text(summary, encoding="utf-8")

print(summary)
print("\nSummary saved:", output_file)


