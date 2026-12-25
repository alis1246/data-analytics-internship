# API Data Processing Pipeline

## Overview
A Python-based pipeline that extracts data
from a public REST API, cleans it, validates
records and stores them in PostgreSQL.

## Technologies
- Python
- Pandas
- Requests
- SQLAlchemy
- PostgreSQL

## Features
- API data extraction
- Data transformation
- Data validation
- PostgreSQL integration
- CSV report generation

## Installation

pip install -r requirements.txt

## Configuration

Create a .env file using .env.example
and provide your PostgreSQL credentials.

## Execution

python part-11-building-data-pipeline.py

## Outputs
Processed data is exported to the reports
directory.

## Limitations
The pipeline currently performs full
extraction rather than incremental loading.
