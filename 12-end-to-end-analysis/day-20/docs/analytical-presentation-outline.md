# Analytical Presentation — Online Retail Performance Analysis

## 1. Project Objective

The objective of this project is to analyze online retail transactions to understand sales performance, product demand, geographic contribution, and customer purchasing behavior.

The analysis aims to identify important business trends, evaluate performance indicators, and provide evidence-based recommendations to support business decisions.

## 2. Dataset Overview

- Dataset name: Online Retail Dataset
- Original records: 541,909
- Original columns: 8
- Reporting period: 1 December 2010 to 9 December 2011
- Exact duplicate records removed: 5,268
- Valid records after cleaning: 534,129
- Invalid records excluded: 2,512
- Cancellation records identified: 9,251
- Sales records after excluding cancellations: 524,878
- Countries represented: 38

Important columns: InvoiceNo, StockCode, Description, Quantity, InvoiceDate, UnitPrice, CustomerID, Country.

## 3. Data Preparation

- Duplicate handling: 5,268 exact duplicate records were removed.
- Missing-value handling: Missing CustomerIDs were retained for general sales analysis but excluded from customer-level metrics. There were 132,186 sales rows with missing CustomerIDs.
- Cancellation handling: 9,251 cancellation records were identified using invoice numbers beginning with "C" and excluded from the cleaned sales dataset.
- Return handling: The original dataset contains 9,251 negative-quantity records. All of them belong to cancellation invoices, so they were excluded along with cancellations. The final cleaned sales dataset contains no negative quantities.
- Invalid-record handling: 2,512 records were excluded. These records had non-positive UnitPrice values under the validation rules.
- Revenue calculation: Revenue was calculated as Quantity × UnitPrice.

## 4. KPI Definitions and Results

| KPI | Actual result |
|---|---:|
| Net Revenue | £10,642,110.80 |
| Valid Sales Invoices | 19,960 |
| Average Order Value | £533.17 |
| Net Quantity Sold | 5,572,420 |
| Identifiable Customers | 4,338 |
| Repeat Customers | 2,845 |
| Repeat Purchase Rate | 65.58% |

Net revenue is the sum of transaction revenue in the cleaned sales dataset. Because all negative-quantity records were excluded with cancellations, this figure does not account for those negative transactions as returns.

Repeat Purchase Rate = 2,845 / 4,338 × 100 = 65.58%.

Average Order Value = £10,642,110.80 / 19,960 = £533.17.

## 5. Key Findings

### Finding 1 — Monthly Revenue

- Evidence: November 2011 recorded the highest revenue among the full months from January to November 2011, at £1,503,866.78.
- February 2011 recorded the lowest revenue among those full months, at £522,545.56.
- November revenue was approximately 30.63% higher than October revenue.
- Revenue increased approximately 118.01% from January to November 2011.

Business interpretation:

Revenue increased substantially over much of the January–November period, although performance fluctuated between months. November showed particularly strong performance.

December 2011 recorded £637,790.33, but the dataset only covers December through 9 December 2011. It should not be compared directly with full months.

### Finding 2 — Product Performance

The highest-revenue entries were:

| Product | Net Revenue |
|---|---:|
| DOTCOM POSTAGE | £206,248.77 |
| REGENCY CAKESTAND 3 TIER | £174,156.54 |
| PAPER CRAFT, LITTLE BIRDIE | £168,469.60 |
| WHITE HANGING HEART T-LIGHT HOLDER | £104,284.24 |
| PARTY BUNTING | £99,445.23 |

Business interpretation:

DOTCOM POSTAGE is the highest-revenue entry, but it represents a postage service rather than a physical retail product.

Among these entries, REGENCY CAKESTAND 3 TIER is the highest-revenue physical product.

PAPER CRAFT, LITTLE BIRDIE requires further validation because its recorded quantity is 80,995 across only one invoice. This unusually large transaction should be investigated before making inventory decisions.

Revenue alone does not establish product profitability.

### Finding 3 — Geographic Performance

The highest-revenue countries were:

| Country | Net Revenue |
|---|---:|
| United Kingdom | £9,001,744.09 |
| Netherlands | £285,446.34 |
| EIRE | £283,140.52 |
| Germany | £228,678.40 |
| France | £209,625.37 |

Business interpretation:

The United Kingdom contributes approximately 84.59% of total cleaned sales revenue.

This indicates substantial geographic revenue concentration. Management should investigate the reasons for this concentration and evaluate opportunities in other markets.

However, revenue contribution alone does not establish market profitability.

### Finding 4 — Customer Behavior

- Identifiable customers: 4,338
- Repeat customers: 2,845
- Repeat purchase rate: 65.58%
- Sales rows without CustomerID: 132,186

Business interpretation:

Approximately 65.58% of identifiable purchasing customers placed sales orders across at least two distinct invoices.

This suggests repeat purchasing among identifiable customers. However, missing CustomerIDs limit the coverage of customer-level analysis, so the result should not be generalized to all buyers.

## 6. Business Recommendations

1. **Monitor monthly revenue:** Investigate monthly fluctuations by comparing invoice counts, average order value, product demand, and transaction patterns. Pay particular attention to the strong November performance and the incomplete December reporting period.

2. **Review product demand and data quality:** Evaluate high-revenue physical products for inventory planning. Investigate the unusually large PAPER CRAFT, LITTLE BIRDIE transaction before using it for demand forecasting.

3. **Evaluate geographic concentration:** Study the United Kingdom's large revenue contribution and investigate opportunities in other countries. Consider customer demand, delivery costs, and operating expenses before expanding.

## 7. Limitations

- The dataset does not contain product costs or operating expenses, so profit and profit margins cannot be calculated.
- Missing CustomerIDs limit customer-level analysis.
- All negative-quantity records belong to cancellation invoices and are excluded from the cleaned sales dataset. The current revenue calculation therefore does not separately account for returns.
- December 2011 is incomplete, ending on 9 December.
- Historical patterns do not guarantee future performance.
- Unusually large transactions require validation before being used for forecasting or inventory decisions.
- Revenue concentration does not automatically indicate market profitability.

## 8. Conclusion

The analysis covers 541,909 original transaction records and produces 524,878 cleaned sales records after duplicate removal, validation, and cancellation exclusion.

The cleaned dataset records £10.64 million in revenue, with an average order value of £533.17 and 4,338 identifiable customers.

The main findings include strong November revenue performance, substantial United Kingdom revenue concentration, high revenue from selected product entries, and a 65.58% repeat purchase rate among identifiable customers.

These findings provide a basis for further investigation and business planning. Before major decisions are made, management should validate unusual transactions, obtain product-cost information, and improve customer identification and return tracking.