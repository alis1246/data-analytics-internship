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

repeat_count = customers["IsRepeatCustomer"].sum()
customer_count = customers["CustomerID"].nunique()

repeat_rate = (
    repeat_count / customer_count * 100
    if customer_count else 0
)

recommendations = []

if len(monthly) >= 2:
    latest = monthly.iloc[-1]["NetRevenue"]
    previous = monthly.iloc[-2]["NetRevenue"]

    if previous != 0:
        growth = ((latest - previous) / abs(previous)) * 100

        if growth < 0:
            recommendations.append({
                "Finding": "Monthly net revenue declined",
                "Recommendation": (
                    "Investigate invoice count, average order value "
                    "and returns to identify the contributing factors."
                ),
                "Priority": "High",
                "Measurement": "Monthly net revenue and sales invoice count"
            })
        else:
            recommendations.append({
                "Finding": "Monthly net revenue did not decline",
                "Recommendation": (
                    "Continue monitoring monthly performance "
                    "and investigate significant future changes."
                ),
                "Priority": "Medium",
                "Measurement": "Monthly net revenue"
            })
    else:
        recommendations.append({
            "Finding": "Previous month had zero net revenue",
            "Recommendation": (
                "Review transaction records before calculating "
                "monthly growth."
            ),
            "Priority": "High",
            "Measurement": "Monthly revenue reconciliation"
        })

if customer_count > 0 and repeat_rate < 50:
    recommendations.append({
        "Finding": "Repeat customer rate is below 50%",
        "Recommendation": (
            "Investigate customer purchasing frequency and evaluate "
            "retention initiatives."
        ),
        "Priority": "Medium",
        "Measurement": "Repeat customer rate"
    })

if not products.empty:
    recommendations.append({
        "Finding": f"Top product is {products.iloc[0]['Description']}",
        "Recommendation": (
            "Review its inventory availability, demand patterns "
            "and return behavior."
        ),
        "Priority": "Medium",
        "Measurement": "Product net revenue and return value"
    })

if not countries.empty:
    recommendations.append({
        "Finding": f"Top country is {countries.iloc[0]['Country']}",
        "Recommendation": (
            "Evaluate opportunities in this market using "
            "customer demand, delivery and operating cost data."
        ),
        "Priority": "Medium",
        "Measurement": "Country-level net revenue and order count"
    })

recommendation_df = pd.DataFrame(recommendations)

output_file = report_dir / "business-recommendations.csv"
recommendation_df.to_csv(output_file, index=False)

print("BUSINESS RECOMMENDATIONS")
print(recommendation_df.to_string(index=False))

print("\nRecommendations saved:", output_file)

# independent challenge
# Scenario: A technology retailer has identified three problems. Your task is to classify 
# each finding, propose an action and define a measurable KPI.

import pandas as pd
from pathlib import Path

base_dir = Path("12-end-to-end-analysis/day-20/outputs")
report_dir = Path("12-end-to-end-analysis/day-20/reports")
report_dir.mkdir(parents=True, exist_ok=True)

findings = pd.DataFrame({
    "Finding": [
        "Monthly revenue declined by 15%",
        "Repeat customer rate is 25%",
        "Laptop revenue is the highest"
    ],
    "Impact": ["High", "Medium", "High"],
    "Effort": ["Low", "Medium", "High"],
    "Recommendation": [
        "Investigate order volume, average order value and returns",
        "Evaluate customer retention initiatives",
        "Review inventory availability and product return behavior"
    ],
    "KPI": [
        "Monthly net revenue and invoice count",
        "Repeat customer rate",
        "Product net revenue and return value"
    ]
})

def prioritize(row):
    if row["Impact"] == "High" and row["Effort"] == "Low":
        return "High"
    elif row["Impact"] == "High" and row["Effort"] == "High":
        return "Strategic"
    else:
        return "Medium"

findings["Priority"] = findings.apply(prioritize, axis=1)

output_file = Path(report_dir / "challenge-business-recommendations.csv")
findings.to_csv(output_file, index=False)

print("PRIORITIZED RECOMMENDATIONS")
print(findings.to_string(index=False))

print("\nSaved:", output_file)


