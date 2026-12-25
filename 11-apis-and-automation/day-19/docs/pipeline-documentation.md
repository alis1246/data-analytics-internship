# Day 19 – API Data Pipeline Documentation

## 1. Project Overview

This project demonstrates an automated data extraction and processing workflow using Python.

The workflow retrieves data from a public REST API, processes and validates the response, stores the cleaned records in PostgreSQL, and exports the results to CSV.

## 2. Tools and Technologies

| Tool | Purpose |
|---|---|
| Python | Main programming language |
| Requests | API communication |
| Pandas | Data cleaning and transformation |
| SQLAlchemy | Database interaction |
| PostgreSQL | Data storage |
| python-dotenv | Environment variable management |
| BeautifulSoup | HTML data extraction |

## 3. Pipeline Architecture

The pipeline follows these stages:

1. Extract data from a public REST API.
2. Convert the JSON response into a Pandas DataFrame.
3. Remove duplicate records.
4. Handle missing and invalid values.
5. Validate required columns and records.
6. Load processed records into PostgreSQL.
7. Export the processed data to CSV.

## 4. Data Source

**API:** JSONPlaceholder

**Endpoint:** https://jsonplaceholder.typicode.com/posts

**HTTP Method:** GET

The API returns sample post records in JSON format.

Important fields:

| Field | Description |
|---|---|
| userId | ID of the user who created the post |
| id | Unique post identifier |
| title | Post title |
| body | Post content |

## 5. Data Processing and Validation

The pipeline applies the following operations:

- Removes duplicate post IDs.
- Handles missing title and body values.
- Removes leading and trailing whitespace.
- Checks that required fields are present.
- Converts ID fields to integer types.

Records that do not satisfy the validation rules should not be loaded into the database.

## 6. Database Design

**Database:** PostgreSQL

**Table:** pipeline_posts

| Column | Data Type | Description |
|---|---|---|
| id | Integer | Unique post ID |
| userId | Integer | User ID |
| title | Text | Post title |
| body | Text | Post content |

The pipeline uses SQLAlchemy to interact with PostgreSQL.

## 7. Output Files

The pipeline generates a CSV file:

`reports/data_pipeline/pipeline_posts.csv`

The processed records are also stored in the PostgreSQL table `pipeline_posts`.

## 8. Configuration

Database credentials are stored in a root-level `.env` file.

Required variables:

- DB_HOST
- DB_PORT
- DB_NAME
- DB_USER
- DB_PASSWORD

Credentials must not be committed to GitHub.

## 9. Execution Instructions

1. Activate the project's virtual environment.
2. Install dependencies using `pip install -r requirements.txt`.
3. Configure the database credentials in `.env`.
4. Ensure PostgreSQL is running and the target database exists.
5. Run the pipeline:

   `python 11-apis-and-automation/day-19/part-11-building-data-pipeline.py`

6. Check the generated CSV and PostgreSQL table.

## 10. Error Handling

The workflow should handle:

- API connection failures.
- Unsuccessful HTTP responses.
- Invalid or unexpected JSON responses.
- Database connection errors.
- Database insertion failures.
- Missing or invalid data.

Failed operations should be reported clearly. Database transactions should be rolled back when a database operation fails.

## 11. Limitations

- The API provides demonstration data, not live business transactions.
- The pipeline performs a full extraction rather than incremental extraction.
- Automated scheduling is not implemented.
- Production monitoring and alerting are not implemented.
- Data quality depends on the source API.

## 12. Future Improvements

- Add incremental data extraction.
- Schedule automatic pipeline execution.
- Add structured logging and monitoring.
- Create automated tests for data validation.
- Add retry handling and notifications.
- Connect the processed data to a Power BI dashboard.