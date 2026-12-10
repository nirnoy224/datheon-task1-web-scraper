#Task  1:web scraper
import requests
from bs4 import BeautifulSoup
import csv
import json
import time
# ==========================================
# TASK 1: AUTONOMOUS WEB SCRAPER
# Datheon Python Internship
# ==========================================

import requests
from bs4 import BeautifulSoup
import csv
import json
import time
from urllib.parse import urljoin

# Website URL
BASE_URL = "https://books.toscrape.com/"
current_url = BASE_URL

# Store scraped data
all_books = []

# Request headers
headers = {
    "User-Agent": "Mozilla/5.0"
}

print("Web Scraper Started...")

# Pagination loop
while current_url and len(all_books) < 100:

    print("Scraping:", current_url)

    try:
        response = requests.get(
            current_url,
            headers=headers,
            timeout=20
        )

        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        books = soup.find_all("article", class_="product_pod")

        for book in books:

            if len(all_books) >= 100:
                break

            title = book.h3.a["title"]

            price = book.find(
                "p", class_="price_color"
            ).get_text(strip=True)

            availability = book.find(
                "p", class_="instock availability"
            ).get_text(strip=True)

            rating = book.find(
                "p", class_="star-rating"
            )["class"][1]

            image = book.find("img")["src"]

            product_url = urljoin(
                current_url,
                book.h3.a["href"]
            )

            book_data = {
                "title": title,
                "price": price,
                "availability": availability,
                "rating": rating,
                "image_url": urljoin(current_url, image),
                "product_url": product_url
            }

            all_books.append(book_data)

        # Find next page
        next_page = soup.find("li", class_="next")

        if next_page:
            next_link = next_page.a["href"]
            current_url = urljoin(current_url, next_link)
        else:
            current_url = None

        time.sleep(1)

    except requests.exceptions.RequestException as error:
        print("Request Error:", error)
        break

    except (AttributeError, KeyError, IndexError) as error:
        print("Data Extraction Error:", error)
        break


# Export data to JSON
with open("books_data.json", "w", encoding="utf-8") as json_file:
    json.dump(all_books, json_file, indent=4, ensure_ascii=False)


# Export data to CSV
if all_books:
    with open("books_data.csv", "w", newline="", encoding="utf-8-sig") as csv_file:

        fieldnames = all_books[0].keys()

        writer = csv.DictWriter(
            csv_file,
            fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(all_books)


# Final Report
print("\n========== SCRAPING COMPLETED ==========")
print("Total Books Collected:", len(all_books))
print("JSON File: books_data.json")
print("CSV File: books_data.csv")
print("========================================")