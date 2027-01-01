
# Data Dictionary

| Column | Description | Data Type |
|---|---|---|
| InvoiceNo | Transaction invoice identifier | String |
| StockCode | Product identifier | String |
| Description | Product description | String |
| Quantity | Number of items purchased or returned | Integer |
| InvoiceDate | Date and time of transaction | Datetime |
| UnitPrice | Price per item | Float |
| CustomerID | Customer identifier | String |
| Country | Customer's country | String |
| Revenue | Quantity multiplied by UnitPrice | Float |
| IsCancellation | Indicates a cancellation invoice | Boolean |
| IsReturn | Indicates a negative-quantity transaction | Boolean |

## Important Notes

- CustomerID is an identifier, not a numerical measurement.
- Negative quantities represent return-related transaction lines.
- Revenue can be negative when quantity is negative.
- InvoiceNo should be treated as a categorical identifier.
