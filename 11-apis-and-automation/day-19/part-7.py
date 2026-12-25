import requests
import pandas as pd
import time

BASE_URL = "https://jsonplaceholder.typicode.com/posts"

all_posts = []
page = 1
limit = 10

while True:
    params = {
        "_page": page,
        "_limit": limit
    }

    response = requests.get(
        BASE_URL,
        params=params,
        timeout=15
    )

    response.raise_for_status()

    page_data = response.json()

    if not page_data:
        break

    all_posts.extend(page_data)

    print(f"Page {page} fetched: {len(page_data)} records")

    page += 1

posts_df = pd.DataFrame(all_posts)

print("\nTotal records:", len(posts_df))
print(posts_df.head())

try:
    response = requests.get(
        BASE_URL,
        timeout=15
    )

    if response.status_code == 429:
        print("API rate limit reached.")

    else:
        response.raise_for_status()
        print("\nAPI request successful.")

except requests.RequestException as error:
    print("Request failed:", error)

def fetch_with_retry(url, max_attempts=3):

    for attempt in range(1, max_attempts + 1):
        try:
            response = requests.get(
                url,
                timeout=15
            )
            response.raise_for_status()
            return response.json()

        except requests.RequestException as error:
            print(f"Attempt {attempt} failed:", error)
            if attempt < max_attempts:
                wait_time = 2 ** (attempt - 1)
                print(f"Retrying in {wait_time} seconds...")
                time.sleep(wait_time)

    print("All attempts failed.")
    return None

result = fetch_with_retry("https://jsonplaceholder.typicode.com/posts/1")

if result is not None:
    print("\nRetrieved post:")
    print(result)

if not posts_df.empty:

    posts_df.to_csv("paginated_posts.csv", index=False)

    print("\nData exported successfully.")
    


