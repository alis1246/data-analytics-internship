import os
import requests
import pandas as pd

from dotenv import load_dotenv

from sqlalchemy import (
    create_engine,
    URL,
    MetaData,
    Table,
    Column,
    Integer,
    String,
    select
)

from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.exc import SQLAlchemyError

load_dotenv()

# 1. Database configuration
database_url = URL.create(
    drivername="postgresql+psycopg2",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT", "5432")),
    database=os.getenv("DB_NAME")
)

engine = create_engine(database_url)

API_URL = "https://jsonplaceholder.typicode.com/users"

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

        records.append({
            "user_id": user.get("id"),
            "full_name": user.get("name"),
            "email": user.get("email"),
            "city": address.get("city"),
            "company": company.get("name")
        })

    # 4. Define table structure
    metadata = MetaData()

    api_users = Table(
        "api_users_sqlalchemy",
        metadata,

        Column("user_id", Integer, primary_key=True),
        Column("full_name", String(150)),
        Column("email", String(150)),
        Column("city", String(100)),
        Column("company", String(150))
    )

    # 5. Create table
    metadata.create_all(engine)

    # 6. Insert or update records
    insert_statement = insert(api_users).values(records)

    upsert_statement = insert_statement.on_conflict_do_update(
        index_elements=["user_id"],
        set_={
            "full_name": insert_statement.excluded.full_name,
            "email": insert_statement.excluded.email,
            "city": insert_statement.excluded.city,
            "company": insert_statement.excluded.company
        }
    )

    with engine.begin() as connection:

        connection.execute(upsert_statement)

        # 7. Retrieve stored records
        query = select(api_users).order_by(api_users.c.user_id)

        df = pd.read_sql(query, connection)

    # 8. Display results
    print("Stored Records:")
    print(df)

    print("\nTotal Records:", len(df))

    # 9. Export data
    df.to_csv("api_users_sqlalchemy.csv", index=False)

    print("\nCSV exported successfully.")

except requests.exceptions.RequestException as error:
    print("API Error:", error)

except SQLAlchemyError as error:
    print("Database Error:", error)

finally:
    engine.dispose()
    print("\nDatabase engine disposed.")

# independent challenge
# Use the comments endpoint:
# https://jsonplaceholder.typicode.com/comments
# Build a workflow that:
# 1. Retrieves all comments.
# 2. Extracts comment ID, post ID, name, email and body.
# 3. Creates a PostgreSQL table named api_comments_sqlalchemy.
# 4. Inserts or updates the records using SQLAlchemy.
# 5. Reads the stored data into a Pandas DataFrame.
# 6. Displays the total number of records.
# 7. Exports the DataFrame to api_comments_sqlalchemy.csv.

import os
import requests
import pandas as pd

from dotenv import load_dotenv

from sqlalchemy import (
    create_engine,
    URL,
    MetaData,
    Table,
    Column,
    Integer,
    String,
    Text,
    select
)

from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.exc import SQLAlchemyError

load_dotenv()

# 1. Database configuration
database_url = URL.create(
    drivername="postgresql+psycopg2",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT", "5432")),
    database=os.getenv("DB_NAME")
)

engine = create_engine(database_url)

API_URL = "https://jsonplaceholder.typicode.com/comments"

try:
    # 2. Retrieve comments
    response = requests.get(API_URL, timeout=15)
    response.raise_for_status()

    comments = response.json()

    # 3. Extract required fields
    records = []

    for comment in comments:
        records.append({
            "comment_id": comment.get("id"),
            "post_id": comment.get("postId"),
            "commenter_name": comment.get("name"),
            "email": comment.get("email"),
            "comment_body": comment.get("body")
        })

    # 4. Define table structure
    metadata = MetaData()

    api_comments = Table(
        "api_comments_sqlalchemy",
        metadata,

        Column("comment_id", Integer, primary_key=True),
        Column("post_id", Integer),
        Column("commenter_name", String(200)),
        Column("email", String(150)),
        Column("comment_body", Text)
    )

    # 5. Create table
    metadata.create_all(engine)

    # 6. Insert or update records
    insert_statement = insert(api_comments).values(records)

    upsert_statement = insert_statement.on_conflict_do_update(
        index_elements=["comment_id"],
        set_={
            "post_id": insert_statement.excluded.post_id,
            "commenter_name": insert_statement.excluded.commenter_name,
            "email": insert_statement.excluded.email,
            "comment_body": insert_statement.excluded.comment_body
        }
    )

    with engine.begin() as connection:

        connection.execute(upsert_statement)

        # 7. Retrieve stored comments
        query = select(api_comments).order_by(
            api_comments.c.comment_id
        )

        df = pd.read_sql(query, connection)

    # 8. Display results
    print("Stored Comments:")
    print(df.head())

    print("\nTotal Records:", len(df))

    # 9. Export report
    df.to_csv(
        "api_comments_sqlalchemy.csv",
        index=False
    )

    print("\nComment report exported successfully.")

except requests.exceptions.RequestException as error:
    print("API Error:", error)

except SQLAlchemyError as error:
    print("Database Error:", error)

finally:
    engine.dispose()
    print("\nDatabase engine disposed.")


