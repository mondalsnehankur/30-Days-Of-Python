from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from solutions.day20_solutions import (
    cat_statistics,
    count_total_languages,
    fetch_json,
    largest_countries,
    most_spoken_languages,
    scrape_uci,
    top_words_from_url,
)

ROMEO_URL = "https://www.gutenberg.org/files/1112/1112-0.txt"
CATS_URL = "https://api.thecatapi.com/v1/breeds"
COUNTRIES_URL = "https://restcountries.com/v3.1/all"
UCI_URL = "https://archive.ics.uci.edu/datasets"

def main():
    print("=== LIVE DAY 20 API EXERCISES ===")

    try:
        print("\\n1. Romeo and Juliet — top 10 words")
        print(top_words_from_url(ROMEO_URL, 10))
    except Exception as exc:
        print("Romeo request failed:", exc)

    try:
        print("\\n2. Cats API")
        cats = fetch_json(CATS_URL)
        print(cat_statistics(cats))
    except Exception as exc:
        print("Cats API request failed:", exc)

    try:
        print("\\n3. Countries API")
        countries = fetch_json(COUNTRIES_URL)
        print("Largest countries:")
        for country in largest_countries(countries, 10):
            print(country.get("name", {}).get("common"), country.get("population"))

        print("\\nMost spoken languages:")
        print(most_spoken_languages(countries, 10))

        print("\\nTotal languages:")
        print(count_total_languages(countries))
    except Exception as exc:
        print("Countries API request failed:", exc)

    try:
        print("\\n4. UCI links")
        links = scrape_uci(UCI_URL)
        print("Found", len(links), "text links.")
        for link in links[:20]:
            print(link)
    except Exception as exc:
        print("UCI request failed:", exc)

if __name__ == "__main__":
    main()
