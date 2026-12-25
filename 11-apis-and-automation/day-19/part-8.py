import requests
import pandas as pd
import time
from bs4 import BeautifulSoup
from urllib.parse import urljoin

base_url = "https://quotes.toscrape.com/"
current_url = base_url
quotes_data = []

while current_url:

    response = requests.get(current_url, timeout=15)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    for quote in soup.select(".quote"):
        quotes_data.append({
            "quote": quote.select_one(".text").get_text(strip=True),
            "author": quote.select_one(".author").get_text(strip=True),
            "tags": ", ".join(
                tag.get_text(strip=True)
                for tag in quote.select(".tag")
            )
        })

    next_button = soup.select_one("li.next a")

    current_url = (
        urljoin(current_url, next_button["href"])
        if next_button else None
    )

    time.sleep(1)

quotes_df = pd.DataFrame(quotes_data)

print("Total quotes:", len(quotes_df))
print(quotes_df.head())

quotes_df.to_csv("scraped_quotes.csv", index=False)

print("Scraped data exported successfully.")

# independent challenge
# Task: Scrape product information from Books to Scrape.
# Extract:
# - Book title
# - Price
# - Availability
# Then:
# 1. Navigate through all catalogue pages.
# 2. Store the extracted information in a DataFrame.
# 3. Display the first five records.
# 4. Calculate the average book price.
# 5. Export the results to scraped_books.csv.

import requests
import pandas as pd
import time
from bs4 import BeautifulSoup
from urllib.parse import urljoin

current_url = "https://books.toscrape.com/catalogue/page-1.html"
books_data = []

while current_url:

    response = requests.get(current_url, timeout=15)
    response.raise_for_status()

    soup = BeautifulSoup(response.content, "html.parser")

    for book in soup.select("article.product_pod"):

        books_data.append({
            "title": book.select_one("h3 a")["title"],
            "price": float(
                book.select_one(".price_color")
                .get_text(strip=True)
                .replace("£", "")
            ),
            "availability": book.select_one(
                ".availability"
            ).get_text(strip=True)
        })

    next_button = soup.select_one("li.next a")

    current_url = (
        urljoin(current_url, next_button["href"])
        if next_button else None
    )
    time.sleep(1)

books_df = pd.DataFrame(books_data)

print("Total books:", len(books_df))
print(books_df.head())

print(
    "\nAverage book price:",
    round(books_df["price"].mean(), 2)
)

books_df.to_csv("scraped_books.csv", index=False)
print("\nBook data exported successfully.")
