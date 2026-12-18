import csv
from bs4 import BeautifulSoup
import requests

URL = "https://quotes.toscrape.com/"


def scrape_quotes_and_headings(url: str = URL):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
    except requests.RequestException as err:
        print(f"Error fetching page: {err}")
        return [], []

    soup = BeautifulSoup(response.text, "html.parser")

    headings = [h.get_text(strip=True) for h in soup.find_all(["h1", "h2"]) if h.get_text(strip=True)]

    quotes = []
    for box in soup.find_all("div", class_="quote"):
        text = box.find("span", class_="text")
        author = box.find("small", class_="author")
        if text and author:
            quotes.append({
                "quote": text.get_text(strip=True),
                "author": author.get_text(strip=True),
            })

    return headings, quotes


def save_results(headings, quotes, csv_file: str = "scraped_quotes.csv"):
    with open(csv_file, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["quote", "author"])
        writer.writeheader()
        writer.writerows(quotes)

    print("\n--- Headings ---")
    for h in headings:
        print("-", h)

    print(f"\n--- Quotes ({len(quotes)} found) ---")
    for item in quotes[:5]:
        print(f"{item['quote']} — {item['author']}")

    print(f"\nSaved all {len(quotes)} quotes to '{csv_file}'.")


if __name__ == "__main__":
    page_headings, page_quotes = scrape_quotes_and_headings()
    save_results(page_headings, page_quotes)
