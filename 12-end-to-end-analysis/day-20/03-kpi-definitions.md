# KPI Definitions

## 1. Revenue KPIs

### Net Revenue
Purpose: Measure revenue after accounting for returns.

Formula:
Sum of Quantity × UnitPrice.

### Average Order Value
Purpose: Measure average net revenue per sales invoice.

Formula:
Net Revenue / Number of valid sales invoices.

## 2. Sales KPIs

### Sales Invoices
Purpose: Measure sales order volume.

Formula:
Count of distinct valid sales invoice numbers.

### Quantity Sold
Purpose: Measure units sold.

Formula:
Sum of valid sales quantities.

## 3. Customer KPIs

### Unique Customers
Purpose: Measure the number of identifiable purchasing customers.

Formula:
Distinct count of non-missing CustomerID.

### Repeat Purchase Rate
Purpose: Measure customer repeat purchasing behavior.

Formula:
Customers with two or more valid sales invoices / Total identifiable purchasing customers × 100.

## 4. Growth KPIs

### Monthly Revenue Growth
Purpose: Measure revenue change from the previous month.

Formula:
(Current Month Revenue - Previous Month Revenue) / Previous Month Revenue × 100.

## 5. Data Considerations

- Exclude cancellation invoices from sales invoice counts.
- Account for returns when calculating net revenue.
- Exclude missing CustomerID values from customer KPIs.
- Do not treat revenue as profit.
- Handle zero previous-month revenue carefully.
- Document all KPI definitions before reporting.