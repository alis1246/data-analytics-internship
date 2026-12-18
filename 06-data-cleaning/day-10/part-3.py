
import pandas as pd

df = pd.read_csv("datasets/raw/messy_sales.csv")

# Add deliberate duplicate records for practice.
df = pd.concat(
    [df, df.iloc[[0, 1, 2]]],
    ignore_index=True
)

# Q1. Display Boolean values indicating whether each row is a duplicate.
print("\nCheck duplicate rows")
print(df.duplicated())


# Q2. Count the total number of exact duplicate rows.
print("\nCount duplicate rows")
print(df.duplicated().sum())


# Q3. Display all duplicate rows, including their first occurrences.
print("\nDisplay all duplicate occurrences")
print(df[df.duplicated(keep=False)])


# Q4. Identify duplicate records based only on OrderID.
print("\nCheck duplicate OrderIDs")
print(df.duplicated(subset=["OrderID"]))


# Q5. Display all records having duplicate OrderIDs.
print("\nDisplay duplicate OrderID records")
duplicate_orders = df[
    df.duplicated(subset=["OrderID"], keep=False)
]
print(duplicate_orders)


# Q6. Remove exact duplicate rows and display the resulting dataset.
print("\nRemove exact duplicates")
df_unique = df.drop_duplicates()
print(df_unique)


# Q7. Remove duplicates based on OrderID, keeping the first occurrence.
print("\nKeep first occurrence of each OrderID")
df_unique_orders = df.drop_duplicates(
    subset=["OrderID"],
    keep="first"
)
print(df_unique_orders)


# Q8. Remove duplicates based on OrderID, keeping the last occurrence.
print("\nKeep last occurrence of each OrderID")
df_last_orders = df.drop_duplicates(
    subset=["OrderID"],
    keep="last"
)
print(df_last_orders)


# Q9. Remove all records belonging to duplicate OrderID groups.
print("\nRemove all duplicate OrderID groups")
df_no_repeated_orders = df.drop_duplicates(
    subset=["OrderID"],
    keep=False
)
print(df_no_repeated_orders)


# Q10. Compare row counts and duplicate counts before and after removing exact duplicate rows.
print("\nCompare before and after cleaning")

before_rows = len(df)
before_duplicates = df.duplicated().sum()

df_cleaned = df.drop_duplicates()

after_rows = len(df_cleaned)
after_duplicates = df_cleaned.duplicated().sum()

print("Rows before cleaning:", before_rows)
print("Duplicates before cleaning:", before_duplicates)
print("Rows after cleaning:", after_rows)
print("Duplicates after cleaning:", after_duplicates)
print("Rows removed:", before_rows - after_rows)

# independent challenge
# Your task:
# 1. Load the original CSV.
# 2. Add three deliberate duplicate rows.
# 3. Display all exact duplicate occurrences.
# 4. Remove only exact duplicate rows.
# 5. Check whether duplicate OrderIDs remain.
# 6. Display the number of records before and after cleaning.
# 7. Export the cleaned dataset to:
# datasets/processed/messy_sales_deduplicated.csv
# 8. Write a short conclusion explaining why removing every repeated OrderID might be incorrect 
# in a real sales dataset.
# Do not use drop_duplicates(subset=["OrderID"]) as your only cleaning operation.

import os
import pandas as pd

df = pd.read_csv("datasets/raw/messy_sales.csv")
records_before = len(df)

# 2. Add three deliberate duplicate rows (e.g., copying the first 3 rows)
deliberate_duplicates = df.iloc[:3].copy()
df_with_dups = pd.concat([df, deliberate_duplicates], ignore_index=True)

# 3. Display all exact duplicate occurrences
exact_duplicates = df_with_dups[df_with_dups.duplicated(keep=False)]
print("All Exact Duplicate Occurrences")
print(exact_duplicates)

# 4. Remove only exact duplicate rows
df_cleaned = df_with_dups.drop_duplicates()

# 5. Check whether duplicate OrderIDs remain
duplicate_order_ids = df_cleaned[
    df_cleaned.duplicated(subset=["OrderID"], keep=False)
]
print("\nRemaining Duplicate OrderIDs")
print(f"Count of rows with duplicate OrderIDs: {len(duplicate_order_ids)}")
if not duplicate_order_ids.empty:
  print(duplicate_order_ids.sort_values("OrderID"))

# 6. Display the number of records before and after cleaning
records_after = len(df_cleaned)
print("\nRecord Counts")
print(f"Records in original dataset: {records_before}")
print(f"Records after adding 3 duplicates: {len(df_with_dups)}")
print(f"Records after removing exact duplicates: {records_after}")

# 7. Export the cleaned dataset to the specified path
output_path = "datasets/processed/messy_sales_deduplicated.csv"
os.makedirs(
    os.path.dirname(output_path), exist_ok=True
) 
df_cleaned.to_csv(output_path, index=False)
print(f"\nCleaned dataset successfully exported to: {output_path}")
