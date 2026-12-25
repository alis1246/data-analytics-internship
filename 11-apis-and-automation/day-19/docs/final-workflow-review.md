# Day 19 – Final Workflow Review

## 1. Objective

Build an automated workflow that extracts data from a public API,
cleans and validates it, stores it in PostgreSQL, and exports
processed records to CSV.

## 2. Pipeline Components

| Stage | Technology |
|---|---|
| Extraction | Python Requests |
| Response handling | JSON |
| Transformation | Pandas |
| Validation | Pandas |
| Database connection | SQLAlchemy |
| Database | PostgreSQL |
| Output | CSV |

## 3. Execution

Main script:

part-11-building-data-pipeline.py

API endpoint:

https://jsonplaceholder.typicode.com/posts

Database table:

pipeline_posts

## 4. Verification Results

| Check | Result |
|---|---|
| API extraction | Record actual result |
| Data cleaning | Record actual result |
| Data validation | Record actual result |
| PostgreSQL loading | Record actual result |
| CSV export | Record actual result |
| Duplicate check | Record actual result |
| Missing-value check | Record actual result |

## 5. Failure Testing

Document which failure scenarios were tested,
what happened, and whether the issue was handled correctly.

## 6. Limitations

- Uses demonstration API data.
- Performs full extraction rather than incremental extraction.
- Does not include automated scheduling.
- Does not include production monitoring.
- Requires database configuration before execution.

## 7. Conclusion

The project demonstrates the fundamental stages of an automated
data extraction and processing workflow using Python and PostgreSQL.

It provides a foundation for building more advanced data pipelines.