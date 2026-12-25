import requests
import pandas as pd

API_URL = "https://jsonplaceholder.typicode.com/users"

try:
    # 1. Retrieve API data
    response = requests.get(API_URL, timeout=15)
    response.raise_for_status()

    users = response.json()

    print("Total Users:", len(users))

    # 2. Safely access nested information
    first_user = users[0]

    print("\nFirst User:")
    print("Name:", first_user.get("name"))
    print("Email:", first_user.get("email"))

    address = first_user.get("address") or {}

    print("City:", address.get("city", "Unknown"))

    # 3. Convert JSON into a DataFrame
    df = pd.json_normalize(users, sep="_")

    print("\nFlattened DataFrame:")
    print(df.head())

    # 4. Select useful columns
    selected_columns = [
        "id",
        "name",
        "username",
        "email",
        "address_city",
        "address_geo_lat",
        "address_geo_lng",
        "company_name"
    ]

    df = df[selected_columns]

    # 5. Rename columns
    df = df.rename(columns={
        "id": "User_ID",
        "name": "Full_Name",
        "username": "Username",
        "email": "Email",
        "address_city": "City",
        "address_geo_lat": "Latitude",
        "address_geo_lng": "Longitude",
        "company_name": "Company"
    })

    # 6. Check missing values
    print("\nMissing Values:")
    print(df.isnull().sum())

    # 7. Export data
    df.to_csv("api_users.csv", index=False)

    print("\nData exported to api_users.csv")

except requests.exceptions.HTTPError as error:
    print("HTTP Error:", error)

except requests.exceptions.Timeout:
    print("Request timed out.")

except requests.exceptions.ConnectionError:
    print("Unable to connect to the API.")

except requests.exceptions.JSONDecodeError:
    print("Invalid JSON response.")

except requests.exceptions.RequestException as error:
    print("Request Error:", error)

# independent challenge
# Use this endpoint:
# https://jsonplaceholder.typicode.com/users
# Build a program that:
# 1. Retrieves all users.
# 2. Extracts each user's name, email, city, phone and company name.
# 3. Converts the extracted records into a Pandas DataFrame.
# 4. Renames the columns to readable names.
# 5. Checks for missing values.
# 6. Displays the number of unique cities.
# 7. Exports the final dataset as user_contact_report.csv.

import requests
import pandas as pd

API_URL = "https://jsonplaceholder.typicode.com/users"

try:
    # 1. Retrieve users
    response = requests.get(API_URL, timeout=15)
    response.raise_for_status()

    users = response.json()

    # 2. Extract required information
    extracted_users = []

    for user in users:
        address = user.get("address") or {}
        company = user.get("company") or {}

        extracted_users.append({
            "name": user.get("name"),
            "email": user.get("email"),
            "city": address.get("city"),
            "phone": user.get("phone"),
            "company": company.get("name")
        })

    # 3. Create DataFrame
    df = pd.DataFrame(extracted_users)

    # 4. Rename columns
    df = df.rename(columns={
        "name": "Full_Name",
        "email": "Email",
        "city": "City",
        "phone": "Phone",
        "company": "Company"
    })

    # 5. Check missing values
    print("Missing Values:")
    print(df.isnull().sum())

    # 6. Count unique cities
    unique_cities = df["City"].nunique()

    print("\nUnique Cities:", unique_cities)

    # 7. Export report
    df.to_csv("user_contact_report.csv", index=False)

    print("\nContact Report:")
    print(df)

    print("\nReport saved successfully.")

except requests.exceptions.HTTPError as error:
    print("HTTP Error:", error)

except requests.exceptions.Timeout:
    print("Request timed out.")

except requests.exceptions.ConnectionError:
    print("Unable to connect to the API.")

except requests.exceptions.JSONDecodeError:
    print("Invalid JSON response.")

except requests.exceptions.RequestException as error:
    print("Request Error:", error)


