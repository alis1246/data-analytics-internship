import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from statsmodels.tsa.stattools import adfuller

# LOAD DATASET
df = pd.read_csv(r"datasets/raw/online_retail.csv", encoding="latin1")

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

df = df.dropna(subset=["InvoiceDate"])

monthly = (df.groupby(df["InvoiceDate"].dt.to_period("M"))["Revenue"].sum())

monthly.index = monthly.index.to_timestamp()
monthly = monthly.asfreq("MS", fill_value=0)

# Q1. Create a time-series DataFrame containing monthly revenue.
ts = pd.DataFrame({"Revenue": monthly})

print(ts.head())

# Q2. Create lag-1 and lag-2 features.
ts["Lag_1"] = ts["Revenue"].shift(1)
ts["Lag_2"] = ts["Revenue"].shift(2)

print(ts.head())

# Q3. Calculate the percentage change in monthly revenue.
ts["Growth"] = ts["Revenue"].pct_change() * 100

print(ts["Growth"].round(2))

# Q4. Calculate the difference between consecutive months.
ts["Difference"] = ts["Revenue"].diff()

print(ts["Difference"])

# Q5. Calculate a 3-month rolling mean.
ts["Rolling_Mean"] = ts["Revenue"].rolling(3).mean()

print(ts[["Revenue", "Rolling_Mean"]])

# Q6. Identify the month with the highest revenue.
print("Highest revenue month:", ts["Revenue"].idxmax())

# Q7. Calculate lag-12 values for monthly revenue.
ts["Lag_12"] = ts["Revenue"].shift(12)

print(ts[["Revenue", "Lag_12"]])

# Q8. Apply the ADF test and display its p-value.
adf_result = adfuller(ts["Revenue"].dropna())

print("ADF p-value:", adf_result[1])

# Q9. Create a first-differenced series and plot it.
differenced = ts["Revenue"].diff()

differenced.plot(figsize=(9, 4))

plt.axhline(0, linestyle="--")
plt.title("First-Differenced Revenue")
plt.tight_layout()
plt.show()

# Q10. Create a chart comparing monthly revenue, lag-1 revenue and 3-month rolling mean.
ts["Lag_1"].plot(label="Previous Month", alpha=0.7)
ts["Revenue"].plot(label="Current Revenue")
ts["Rolling_Mean"].plot(label="3-Month Average")

plt.title("Time-Series Comparison")
plt.legend()
plt.tight_layout()
plt.show()

# independent challenge
# You're working as an analyst for an online retail company.
# Management wants to understand historical revenue behavior before 
# considering a forecasting model.
# Your task is to:
# 1. Create a monthly revenue time series.
# 2. Generate lag-1, lag-2 and lag-3 features.
# 3. Calculate monthly percentage changes.
# 4. Calculate 3-month and 6-month moving averages.
# 5. Apply the ADF stationarity test.
# 6. Calculate first differences.
# 7. Visualize revenue, moving averages and differences.
# 8. Identify the highest and lowest revenue months.
# 9. Write an analytical summary.

import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.stattools import adfuller

# LOAD AND PREPARE DATA
df = pd.read_csv(r"datasets/raw/online_retail.csv", encoding="latin1")

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

df = df.dropna(subset=["InvoiceDate"])

# CREATE MONTHLY TIME SERIES
monthly = (df.groupby(df["InvoiceDate"].dt.to_period("M"))["Revenue"].sum())

monthly.index = monthly.index.to_timestamp()
monthly = monthly.asfreq("MS", fill_value=0)

# CREATE ANALYSIS TABLE
analysis = pd.DataFrame({"Revenue": monthly})

for lag in [1, 2, 3]:
    analysis[f"Lag_{lag}"] = analysis["Revenue"].shift(lag)

analysis["Growth_Percent"] = (
    analysis["Revenue"].pct_change() * 100
)

analysis["MA_3"] = analysis["Revenue"].rolling(3).mean()
analysis["MA_6"] = analysis["Revenue"].rolling(6).mean()

analysis["Difference"] = analysis["Revenue"].diff()

print("TIME-SERIES ANALYSIS")
print(analysis.round(2))

# ADF STATIONARITY TEST
adf_result = adfuller(analysis["Revenue"].dropna())

print("\nADF TEST")
print("Statistic:", round(adf_result[0], 4))
print("P-value:", round(adf_result[1], 4))

if adf_result[1] < 0.05:
    print("Reject unit-root null hypothesis.")
else:
    print("Do not reject unit-root null hypothesis.")

# REVENUE AND MOVING AVERAGES
plt.figure(figsize=(10, 5))

plt.plot(analysis.index, analysis["Revenue"], label="Revenue")
plt.plot(analysis.index, analysis["MA_3"], label="3-Month MA")
plt.plot(analysis.index, analysis["MA_6"], label="6-Month MA")

plt.title("Monthly Revenue Analysis")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# FIRST DIFFERENCES
plt.figure(figsize=(10, 4))

plt.plot(
    analysis.index,
    analysis["Difference"]
)

plt.axhline(0, linestyle="--")

plt.title("Monthly Revenue Changes")
plt.xlabel("Month")
plt.ylabel("Revenue Difference")
plt.tight_layout()
plt.show()

# IDENTIFY EXTREME MONTHS
print("\nHIGHEST REVENUE MONTH")
print(analysis["Revenue"].idxmax())

print("\nLOWEST REVENUE MONTH")
print(analysis["Revenue"].idxmin())

# ANALYTICAL SUMMARY
print("\nFINAL SUMMARY")

print("Observations:", len(analysis))
print("Average revenue:", round(analysis["Revenue"].mean(), 2))
print("Revenue standard deviation:", round(analysis["Revenue"].std(), 2))

print(
    "Average monthly growth:",
    round(analysis["Growth_Percent"].mean(), 2),
    "%"
)

print("ADF p-value:", round(adf_result[1], 4))

print("\nChallenge completed!")


