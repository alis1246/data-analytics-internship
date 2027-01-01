# Final Case Study — Online Retail Performance Analysis

## 1. Executive Overview

This project analyzes an online retail transaction dataset to understand sales performance, product demand, geographic contribution, and customer purchasing behavior.

The original dataset contained 541,909 records. After removing duplicates, validating records, and excluding cancellation invoices, 524,878 sales records remained.

The cleaned sales dataset generated £10,642,110.80 in sales revenue. The analysis identified strong revenue concentration in the United Kingdom, substantial repeat purchasing among identifiable customers, and significant differences in monthly sales performance.

## 2. Business Problem

The business needs to understand:
- How sales performance changes over time.
- Which products generate the highest revenue.
- Which countries contribute most to revenue.
- How customers behave and how frequently they purchase.
- What actions could improve business performance.

## 3. Dataset and Preparation

**Dataset:** Online Retail Dataset

**Reporting period:** 1 December 2010 – 9 December 2011

| Data preparation step | Result |
|---|---:|
| Original records | 541,909 |
| Exact duplicates removed | 5,268 |
| Records after deduplication | 536,641 |
| Valid records | 534,129 |
| Invalid records excluded | 2,512 |
| Cancellation records excluded | 9,251 |
| Final sales records | 524,878 |

Invalid records were excluded because their UnitPrice was non-positive: 2,510 records had a zero price and 2 had a negative price.

Missing CustomerIDs were retained for general sales analysis but excluded from customer-level calculations.

**Important data limitation:** All 9,251 negative-quantity records in this dataset belong to cancellation invoices. Since cancellation invoices were excluded, these negative-quantity records were also excluded. Therefore, the revenue calculated here does not separately account for returns.

## 4. KPI Results

| KPI | Result |
|---|---:|
| Sales Revenue | £10,642,110.80 |
| Valid Sales Invoices | 19,960 |
| Average Order Value | £533.17 |
| Quantity Sold | 5,572,420 |
| Identifiable Customers | 4,338 |
| Repeat Customers | 2,845 |
| Repeat Purchase Rate | 65.58% |

**Definitions:**

- Sales Revenue: Sum of Quantity × UnitPrice after cancellation exclusion.
- Average Order Value: Sales Revenue / Valid Sales Invoices.
- Repeat Purchase Rate: Customers with at least two valid sales invoices / Identifiable purchasing customers.

## 5. Major Analytical Findings

### 5.1 Monthly Revenue

| Month | Revenue |
|---|---:|
| January 2011 | £689,811.61 |
| February 2011 | £522,545.56 |
| March 2011 | £716,215.26 |
| October 2011 | £1,151,263.73 |
| November 2011 | £1,503,866.78 |
| December 2011 | £637,790.33 |

November recorded the highest revenue among the full months, while February recorded the lowest.

November revenue increased approximately 30.63% compared with October.

December is incomplete because the dataset ends on 9 December 2011, so it should not be compared directly with full months.

### 5.2 Product Performance

| Product | Revenue |
|---|---:|
| DOTCOM POSTAGE | £206,248.77 |
| REGENCY CAKESTAND 3 TIER | £174,156.54 |
| PAPER CRAFT, LITTLE BIRDIE | £168,469.60 |
| WHITE HANGING HEART T-LIGHT HOLDER | £106,236.72 |
| PARTY BUNTING | £99,445.23 |

DOTCOM POSTAGE is the highest-revenue entry, although it represents a postage service rather than a physical retail product.

PAPER CRAFT, LITTLE BIRDIE recorded 80,995 units on a single invoice. This unusual transaction should be validated before being used for demand forecasting or inventory decisions.

### 5.3 Geographic Performance

| Country | Revenue |
|---|---:|
| United Kingdom | £9,001,744.09 |
| Netherlands | £285,446.34 |
| EIRE | £283,140.52 |
| Germany | £228,678.40 |
| France | £209,625.37 |

The United Kingdom contributes approximately 84.59% of total sales revenue, showing substantial geographic concentration.

### 5.4 Customer Behavior

- Identifiable customers: 4,338
- Repeat customers: 2,845
- Repeat purchase rate: 65.58%
- Sales records with missing CustomerID: 132,186

The repeat purchase rate indicates that approximately 65.58% of identifiable customers purchased through at least two distinct valid sales invoices.

This result does not represent customers whose transactions could not be linked to a CustomerID.

## 6. Business Recommendations

1. Investigate monthly revenue changes using invoice counts, average order value, and product-level trends.
2. Review high-revenue physical products for inventory planning and demand consistency.
3. Validate unusually large transactions before using them in business forecasts.
4. Investigate the reasons behind the United Kingdom's high revenue contribution.
5. Analyze identifiable customer purchasing patterns to identify opportunities for improving repeat purchases.

## 7. Tools and Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- SQL and PostgreSQL
- Power BI
- DAX
- Git and GitHub
- Markdown

## 8. Limitations

- Product costs and operating expenses are unavailable, so profit cannot be calculated.
- Missing CustomerIDs limit customer-level analysis.
- Negative-quantity records were excluded with cancellation invoices, so returns are not separately reflected in the reported sales revenue.
- December 2011 is incomplete.
- Historical patterns cannot guarantee future performance.
- Unusual transactions may influence product-level findings.

## 9. Conclusion

The project demonstrates an end-to-end data analysis workflow, starting with business requirements and raw transaction data and progressing through data cleaning, exploratory analysis, statistical evaluation, visualization, reporting, and recommendations.

The analysis identifies £10.64 million in sales revenue, a 65.58% repeat purchase rate among identifiable customers, substantial United Kingdom revenue concentration, and strong November sales performance.

The findings provide a foundation for further business investigation. Additional cost, customer, and return information would improve the reliability of future decisions.