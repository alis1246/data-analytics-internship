import requests
import pandas as pd
from pathlib import Path
from dotenv import load_dotenv
from sqlalchemy import create_engine, URL, MetaData, Table, Column, Integer, Text, select
from sqlalchemy.dialects.postgresql import insert
import os

load_dotenv()

engine = create_engine(
    URL.create(
        "postgresql+psycopg2",
        username=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT", "5432"),
        database=os.getenv("DB_NAME")
    )
)

output_folder = Path("reports/data_pipeline")
output_folder.mkdir(parents=True, exist_ok=True)

try:
    response = requests.get("https://jsonplaceholder.typicode.com/posts", timeout=15)
    response.raise_for_status()

    df = pd.DataFrame(response.json())

    df = df.drop_duplicates(subset=["id"])

    for column in ["title", "body"]:
        df[column] = df[column].fillna("").str.strip()

    df = df[
        (df["id"].notna()) &
        (df["userId"].notna()) &
        (df["title"] != "") &
        (df["body"] != "")
    ].copy()

    df["id"] = df["id"].astype(int)
    df["userId"] = df["userId"].astype(int)

    metadata = MetaData()

    posts = Table(
        "pipeline_posts",
        metadata,
        Column("id", Integer, primary_key=True),
        Column("user_id", Integer),
        Column("title", Text),
        Column("body", Text)
    )

    metadata.create_all(engine)

    records = df.rename(columns={"userId": "user_id"}).to_dict("records")

    statement = insert(posts).values(records)

    statement = statement.on_conflict_do_update(
        index_elements=["id"],
        set_={
            "user_id": statement.excluded.user_id,
            "title": statement.excluded.title,
            "body": statement.excluded.body
        }
    )

    with engine.begin() as connection:
        connection.execute(statement)

        result_df = pd.read_sql(
            select(posts).order_by(posts.c.id),
            connection
        )

    result_df.to_csv(output_folder / "pipeline_posts.csv", index=False)

    print("Pipeline completed successfully.")
    print("Records processed:", len(df))
    print(result_df.head())

except (requests.RequestException, Exception) as error:
    print("Pipeline failed:", error)

finally:
    engine.dispose()

# independent challenge
# Build another pipeline using the /comments API endpoint.
# Requirements:
# 1. Extract comments from the API.
# 2. Remove duplicate comment IDs.
# 3. Clean name, email and body fields.
# 4. Validate required fields.
# 5. Load records into a PostgreSQL table named pipeline_comments.
# 6. Export the processed data to pipeline_comments.csv.

import requests
import pandas as pd
from pathlib import Path
from dotenv import load_dotenv
from sqlalchemy import create_engine, URL, MetaData, Table, Column, Integer, Text, select
from sqlalchemy.dialects.postgresql import insert
import os

load_dotenv()

engine = create_engine(
    URL.create(
        "postgresql+psycopg2",
        username=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT", "5432"),
        database=os.getenv("DB_NAME")
    )
)

output_folder = Path("reports/comments_pipeline")
output_folder.mkdir(parents=True, exist_ok=True)

try:
    response = requests.get("https://jsonplaceholder.typicode.com/comments", timeout=15)
    response.raise_for_status()

    df = pd.DataFrame(response.json())

    df = df.drop_duplicates(subset=["id"])

    for column in ["name", "email", "body"]:
        df[column] = df[column].fillna("").str.strip()

    df = df[
        df["id"].notna() &
        df["postId"].notna() &
        (df["name"] != "") &
        (df["email"] != "") &
        (df["body"] != "")
    ].copy()

    df["id"] = df["id"].astype(int)
    df["postId"] = df["postId"].astype(int)

    metadata = MetaData()

    comments = Table(
        "pipeline_comments",
        metadata,
        Column("id", Integer, primary_key=True),
        Column("post_id", Integer),
        Column("name", Text),
        Column("email", Text),
        Column("body", Text)
    )

    metadata.create_all(engine)

    records = df.rename(columns={"postId": "post_id"}).to_dict("records")

    statement = insert(comments).values(records)

    statement = statement.on_conflict_do_update(
        index_elements=["id"],
        set_={
            "post_id": statement.excluded.post_id,
            "name": statement.excluded.name,
            "email": statement.excluded.email,
            "body": statement.excluded.body
        }
    )

    with engine.begin() as connection:
        connection.execute(statement)

        result_df = pd.read_sql(
            select(comments).order_by(comments.c.id),
            connection
        )

    result_df.to_csv(output_folder / "pipeline_comments.csv", index=False)

    print("Comments pipeline completed.")
    print("Records processed:", len(df))
    print(result_df.head())

except Exception as error:
    print("Pipeline failed:", error)

finally:
    engine.dispose()
