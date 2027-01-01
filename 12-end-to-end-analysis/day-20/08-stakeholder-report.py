import pandas as pd
from pathlib import Path

base_dir = Path("12-end-to-end-analysis/day-20/outputs")
report_dir = Path("12-end-to-end-analysis/day-20/reports")
report_dir.mkdir(parents=True, exist_ok=True)

monthly = pd.read_csv(base_dir / "monthly_revenue.csv")
products = pd.read_csv(base_dir / "top_products.csv")
countries = pd.read_csv(base_dir / "country_performance.csv")
customers = pd.read_csv(base_dir / "customer_summary.csv")
quality = pd.read_csv(base_dir / "data_quality_report.csv")

monthly = monthly.sort_values("Month")
products = products.sort_values("NetRevenue", ascending=False)
countries = countries.sort_values("NetRevenue", ascending=False)

gross_sales = monthly["NetRevenue"].sum()
best_month = monthly.loc[monthly["NetRevenue"].idxmax()]
worst_month = monthly.loc[monthly["NetRevenue"].idxmin()]
best_product = products.iloc[0]
best_country = countries.iloc[0]

customer_count = customers["CustomerID"].nunique()
repeat_count = customers["IsRepeatCustomer"].sum()
repeat_rate = repeat_count / customer_count * 100 if customer_count else 0

report = f"""
# Online Retail Business Analysis Report

## 1. Business Objective

Evaluate historical retail performance and identify opportunities
to improve sales, product performance and customer retention.

## 2. Dataset Overview

- Records analyzed: {len(monthly)} monthly revenue observations
- Identifiable customers: {customer_count}
- Reporting period: {monthly.iloc[0]['Month']} to {monthly.iloc[-1]['Month']}

## 3. Key Findings

### Monthly Performance

- Highest revenue month: {best_month['Month']}
- Revenue in that month: {best_month['NetRevenue']:,.2f}
- Lowest revenue month: {worst_month['Month']}
- Revenue in that month: {worst_month['NetRevenue']:,.2f}

### Product Performance

- Highest net revenue product: {best_product['Description']}
- Net revenue: {best_product['NetRevenue']:,.2f}

### Geographic Performance

- Highest net revenue country: {best_country['Country']}
- Net revenue: {best_country['NetRevenue']:,.2f}

### Customer Performance

- Identifiable customers: {customer_count}
- Repeat customers: {repeat_count}
- Repeat customer rate: {repeat_rate:.2f}%

## 4. Business Recommendations

1. Investigate the factors behind lower-performing months.
2. Review inventory and availability of high-revenue products.
3. Evaluate opportunities in the strongest geographic markets.
4. Develop customer retention initiatives for one-time purchasers.

## 5. Limitations

- Missing customer IDs limit customer-level analysis.
- Revenue is not equivalent to profit because cost data is unavailable.
- Returns affect net revenue and should be investigated separately.
- Historical performance does not guarantee future performance.

## 6. Conclusion

The analysis identifies historical sales patterns, product performance,
geographic contributions and repeat-purchase behavior.
Management should investigate the underlying drivers before
implementing the recommendations.
"""

report_path = report_dir / "stakeholder-analysis-report.md"
report_path.write_text(report, encoding="utf-8")

print("Report generated:", report_path)
print("\n" + report)

# independent challenge
# Scenario: A technology retailer's manager wants a short report explaining which products perform 
# best and how revenue changes across months.
# Your task is to generate a stakeholder-friendly Markdown report from this sample dataset.

import pandas as pd
from pathlib import Path

base_dir = Path("12-end-to-end-analysis/day-20/outputs")
report_dir = Path("12-end-to-end-analysis/day-20/reports")
report_dir.mkdir(parents=True, exist_ok=True)
data = {
    "Month": ["January", "February", "March"],
    "Revenue": [150000, 120000, 180000]
}

product_data = {
    "Product": ["Laptop", "Mouse", "Monitor"],
    "Revenue": [250000, 15000, 185000]
}

monthly = pd.DataFrame(data)
products = pd.DataFrame(product_data)

best_month = monthly.loc[monthly["Revenue"].idxmax()]
worst_month = monthly.loc[monthly["Revenue"].idxmin()]
best_product = products.loc[products["Revenue"].idxmax()]

growth = (
    (monthly.iloc[-1]["Revenue"] - monthly.iloc[0]["Revenue"])
    / monthly.iloc[0]["Revenue"]
) * 100

report = f"""
# Technology Retail Performance Report

## Business Overview

Total revenue: {monthly['Revenue'].sum():,.2f}

## Monthly Performance

Best month: {best_month['Month']}
Revenue: {best_month['Revenue']:,.2f}

Lowest month: {worst_month['Month']}
Revenue: {worst_month['Revenue']:,.2f}

January to March revenue growth: {growth:.2f}%

## Product Performance

Best-performing product: {best_product['Product']}
Revenue: {best_product['Revenue']:,.2f}

## Recommendations

1. Investigate the reasons behind February's revenue decline.
2. Maintain sufficient inventory of high-performing products.
3. Analyze customer demand before expanding product availability.

## Limitations

This report uses a small sample dataset.
It does not include costs, profit margins or customer-level information.
"""

output = Path(report_dir / "challenge-stakeholder-report.md")
output.write_text(report, encoding="utf-8")

print(report)
print("\nReport saved:", output)


