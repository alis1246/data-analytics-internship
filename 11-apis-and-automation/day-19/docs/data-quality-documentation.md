# Inventory Data Quality Documentation

## 1. Overview

This workflow validates inventory records from multiple CSV files before using them for inventory analysis.

Its purpose is to identify incomplete, invalid, and duplicate records and separate valid records from records that need correction.

## 2. Data Sources

**Input folder:** `datasets/inventory/`

The workflow reads inventory CSV files from this folder.

Expected columns:

| Column | Description |
|---|---|
| Product | Product name |
| Category | Product category |
| Stock | Available inventory quantity |
| Price | Price per unit |

## 3. Validation Rules

| Field | Validation rule |
|---|---|
| Product | Must not be missing or blank |
| Category | Must not be missing or blank |
| Stock | Must be numeric and non-negative |
| Price | Must be numeric and positive |

## 4. Duplicate Detection

Duplicate records are identified using the available inventory fields.

Duplicate records should be investigated because they may represent repeated entries rather than separate inventory transactions.

## 5. Missing and Invalid Values

The workflow checks for:

- Missing product names.
- Missing categories.
- Missing stock quantities.
- Missing prices.
- Non-numeric stock or price values.
- Negative stock quantities.
- Zero or negative prices.

Invalid records are separated from valid records instead of being silently accepted.

## 6. Record Separation

The workflow produces two groups:

**Valid records:** Records that satisfy the defined validation rules.

**Invalid records:** Records containing missing values, invalid numeric values, negative stock, non-positive prices, or duplicate entries.

## 7. Inventory Calculation

For valid records, inventory value is calculated as:

Inventory Value = Stock × Price

Category-level inventory summaries can then be generated using Pandas groupby operations.

## 8. Output

**Output folder:** `reports/inventory/`

The workflow saves processed inventory data and category-level summary results.

Check the actual Python script for the exact output filenames.

## 9. Limitations

- The source files are assumed to follow a consistent column structure.
- Duplicate detection is based on available fields, not a unique transaction ID.
- Missing stock and price values should be investigated rather than automatically assumed to be zero.
- The workflow does not automatically correct the original source files.
- No automated scheduling or monitoring is implemented.

## 10. Future Improvements

- Add unique inventory transaction IDs.
- Generate a detailed validation report.
- Track data-quality issues over time.
- Add automated tests.
- Notify users when invalid records are detected.
- Integrate inventory reports with a BI dashboard.