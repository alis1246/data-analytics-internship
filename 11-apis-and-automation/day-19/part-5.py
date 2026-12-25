import os
import requests
import psycopg2
import pandas as pd

from dotenv import load_dotenv

load_dotenv()

# 1. Database configuration
DB_CONFIG = {
    "host": os.getenv("DB_HOST"),
    "port": os.getenv("DB_PORT", "5432"),
    "database": os.getenv("DB_NAME"),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD")
}

API_URL = "https://jsonplaceholder.typicode.com/users"

connection = None

try:
    # 2. Retrieve API data
    response = requests.get(API_URL, timeout=15)
    response.raise_for_status()

    users = response.json()

    # 3. Extract required fields
    records = []

    for user in users:
        address = user.get("address") or {}
        company = user.get("company") or {}

        records.append((
            user.get("id"),
            user.get("name"),
            user.get("email"),
            address.get("city"),
            company.get("name")
        ))

    # 4. Connect to PostgreSQL
    connection = psycopg2.connect(**DB_CONFIG)

    cursor = connection.cursor()

    print("Connected to PostgreSQL!")

    # 5. Create table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS api_users (
            user_id INT PRIMARY KEY,
            full_name VARCHAR(150),
            email VARCHAR(150),
            city VARCHAR(100),
            company VARCHAR(150)
        )
    """)

    # 6. Insert or update records
    insert_query = """
        INSERT INTO api_users
        (user_id, full_name, email, city, company)
        VALUES (%s, %s, %s, %s, %s)
        ON CONFLICT (user_id)
        DO UPDATE SET
            full_name = EXCLUDED.full_name,
            email = EXCLUDED.email,
            city = EXCLUDED.city,
            company = EXCLUDED.company
    """

    cursor.executemany(insert_query, records)

    connection.commit()

    print("\nRecords processed:", len(records))

    # 7. Retrieve stored records
    cursor.execute("""
        SELECT * FROM api_users
        ORDER BY user_id
    """)

    stored_records = cursor.fetchall()

    # 8. Convert results into DataFrame
    columns = [
        "User_ID",
        "Full_Name",
        "Email",
        "City",
        "Company"
    ]

    df = pd.DataFrame(stored_records, columns=columns)

    print("\nStored Database Records:")
    print(df)

    print("\nTotal Records:", len(df))

    # 9. Export a report
    df.to_csv("api_users_from_db.csv", index=False)

    print("\nReport exported successfully.")

except requests.exceptions.RequestException as error:
    print("API Error:", error)

except psycopg2.Error as error:
    if connection:
        connection.rollback()

    print("Database Error:", error)

except (ValueError, TypeError) as error:
    print("Data Processing Error:", error)

finally:
    if connection:
        connection.close()
        print("\nDatabase connection closed.")

# independent challenge
# Use this API endpoint:
# https://jsonplaceholder.typicode.com/comments
# Build a program that:
# 1. Retrieves all comments.
# 2. Extracts comment ID, post ID, name, email and body.
# 3. Connects to PostgreSQL.
# 4. Creates a table called api_comments.
# 5. Inserts all comments into the table.
# 6. Handles duplicate comment IDs using ON CONFLICT.
# 7. Retrieves the stored comments.
# 8. Displays the total number of records.

import os
import requests
import psycopg2
import pandas as pd

from dotenv import load_dotenv

load_dotenv()

# 1. Database configuration
DB_CONFIG = {
    "host": os.getenv("DB_HOST"),
    "port": os.getenv("DB_PORT", "5432"),
    "database": os.getenv("DB_NAME"),
    "user": os.getenv("DB_USER"),
    "password": os.getenv("DB_PASSWORD")
}

API_URL = "https://jsonplaceholder.typicode.com/comments"

connection = None

try:
    # 2. Retrieve comments
    response = requests.get(API_URL, timeout=15)
    response.raise_for_status()

    comments = response.json()

    # 3. Extract required fields
    records = []

    for comment in comments:
        records.append((
            comment.get("id"),
            comment.get("postId"),
            comment.get("name"),
            comment.get("email"),
            comment.get("body")
        ))

    # 4. Connect to PostgreSQL
    connection = psycopg2.connect(**DB_CONFIG)

    cursor = connection.cursor()

    print("Connected to PostgreSQL!")

    # 5. Create table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS api_comments (
            comment_id INT PRIMARY KEY,
            post_id INT,
            commenter_name VARCHAR(200),
            email VARCHAR(150),
            comment_body TEXT
        )
    """)

    # 6. Insert or update records
    insert_query = """
        INSERT INTO api_comments
        (comment_id, post_id, commenter_name, email, comment_body)
        VALUES (%s, %s, %s, %s, %s)
        ON CONFLICT (comment_id)
        DO UPDATE SET
            post_id = EXCLUDED.post_id,
            commenter_name = EXCLUDED.commenter_name,
            email = EXCLUDED.email,
            comment_body = EXCLUDED.comment_body
    """

    cursor.executemany(insert_query, records)

    connection.commit()

    print("\nRecords processed:", len(records))

    # 7. Retrieve stored comments
    cursor.execute("""
        SELECT * FROM api_comments
        ORDER BY comment_id
    """)

    stored_records = cursor.fetchall()

    # 8. Create DataFrame
    columns = [
        "Comment_ID",
        "Post_ID",
        "Commenter_Name",
        "Email",
        "Comment_Body"
    ]

    df = pd.DataFrame(stored_records, columns=columns)

    print("\nStored Comments:")
    print(df.head())

    print("\nTotal Stored Records:", len(df))

except requests.exceptions.RequestException as error:
    print("API Error:", error)

except psycopg2.Error as error:
    if connection:
        connection.rollback()

    print("Database Error:", error)

except (ValueError, TypeError) as error:
    print("Data Processing Error:", error)

finally:
    if connection:
        connection.close()
        print("\nDatabase connection closed.")


