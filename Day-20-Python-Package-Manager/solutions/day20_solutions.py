from __future__ import annotations

import csv
import json
import re
import statistics
from collections import Counter
from pathlib import Path
from urllib.parse import urljoin

import requests

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"


def clean_words(text: str) -> list[str]:
    return re.findall(r"\b[\w']+\b", text.lower(), flags=re.UNICODE)


def top_words(text: str, n: int = 10) -> list[tuple[int, str]]:
    counts = Counter(clean_words(text))
    return [
        (count, word)
        for word, count in sorted(
            counts.items(),
            key=lambda item: (-item[1], item[0])
        )[:n]
    ]


def top_words_from_url(url: str, n: int = 10) -> list[tuple[int, str]]:
    response = requests.get(url, timeout=20)
    response.raise_for_status()
    return top_words(response.text, n)


def numeric_stats(values: list[float]) -> dict[str, float | None]:
    values = [float(value) for value in values if value is not None]

    if not values:
        return {
            "min": None,
            "max": None,
            "mean": None,
            "median": None,
            "std_dev": None,
        }

    return {
        "min": min(values),
        "max": max(values),
        "mean": statistics.mean(values),
        "median": statistics.median(values),
        "std_dev": statistics.stdev(values) if len(values) > 1 else 0.0,
    }


def _parse_range(value: str) -> float | None:
    if not value:
        return None

    match = re.search(r"\d+(?:\.\d+)?", str(value))
    return float(match.group()) if match else None


def cat_statistics(cats: list[dict]) -> dict:
    weights = []
    lifespans = []
    countries = Counter()
    breeds = Counter()

    for cat in cats:
        name = cat.get("name") or "Unknown"
        breeds[name] += 1

        country = cat.get("origin") or cat.get("country") or "Unknown"
        countries[country] += 1

        weight = cat.get("weight", {})
        metric_weight = weight.get("metric") if isinstance(weight, dict) else None
        parsed_weight = _parse_range(metric_weight)
        if parsed_weight is not None:
            weights.append(parsed_weight)

        lifespan = cat.get("life_span") or cat.get("lifespan")
        parsed_lifespan = _parse_range(lifespan)
        if parsed_lifespan is not None:
            lifespans.append(parsed_lifespan)

    return {
        "weight_metric": numeric_stats(weights),
        "lifespan_years": numeric_stats(lifespans),
        "country_frequency": dict(countries.most_common()),
        "breed_frequency": dict(breeds.most_common()),
    }


def fetch_json(url: str):
    response = requests.get(url, timeout=20)
    response.raise_for_status()
    return response.json()


def largest_countries(countries: list[dict], n: int = 10) -> list[dict]:
    return sorted(
        countries,
        key=lambda c: c.get("population", 0) or 0,
        reverse=True
    )[:n]


def most_spoken_languages(countries: list[dict], n: int = 10) -> list[tuple[int, str]]:
    counts = Counter()

    for country in countries:
        languages = country.get("languages", [])
        if languages and isinstance(languages[0], dict):
            counts.update(
                language.get("name")
                for language in languages
                if language.get("name")
            )
        else:
            counts.update(language for language in languages if language)

    return [
        (count, language)
        for language, count in sorted(
            counts.items(),
            key=lambda item: (-item[1], item[0])
        )[:n]
    ]


def count_total_languages(countries: list[dict]) -> int:
    languages = set()

    for country in countries:
        for language in country.get("languages", []):
            if isinstance(language, dict):
                name = language.get("name")
                if name:
                    languages.add(name)
            elif language:
                languages.add(language)

    return len(languages)


def parse_uci_links(html: str, base_url: str) -> list[str]:
    from bs4 import BeautifulSoup

    soup = BeautifulSoup(html, "html.parser")
    links = []

    for anchor in soup.find_all("a", href=True):
        href = urljoin(base_url, anchor["href"])
        text = anchor.get_text(" ", strip=True)
        if text:
            links.append(f"{text} -> {href}")

    return links


def scrape_uci(url: str) -> list[str]:
    response = requests.get(url, timeout=20)
    response.raise_for_status()
    return parse_uci_links(response.text, url)


def load_local_json(filename: str):
    with open(DATA / filename, encoding="utf-8") as f:
        return json.load(f)


def run_offline_demo():
    print("=== OFFLINE DAY 20 EXERCISES ===")

    sample_text = (DATA / "sample_romeo_and_juliet.txt").read_text(encoding="utf-8")
    print("\\nTop words:")
    print(top_words(sample_text, 10))

    cats = load_local_json("sample_cats.json")
    print("\\nCat statistics:")
    print(json.dumps(cat_statistics(cats), indent=2))

    countries = load_local_json("sample_countries.json")
    print("\\nLargest countries:")
    print([
        {"name": c.get("name"), "population": c.get("population")}
        for c in largest_countries(countries, 10)
    ])

    print("\\nMost spoken languages:")
    print(most_spoken_languages(countries, 10))

    print("\\nTotal languages:")
    print(count_total_languages(countries))


if __name__ == "__main__":
    run_offline_demo()
