"""Collect article metadata from The Economist's RSS feed.

Step 1 of the pipeline. Downloads the "latest" RSS feed once, extracts the
title, link, publication date and summary of every entry, and saves them
to ``data/economist_articles.csv``.

The feed only lists the entries available at the moment of the request,
so running this script again later produces a different dataset.

Usage:
    python scraper.py
"""

from pathlib import Path

import feedparser
import pandas as pd
import requests

# The Economist RSS feed
URL = "https://www.economist.com/latest/rss.xml"

# Output location
OUTPUT_DIR = Path("data")
OUTPUT_FILE = OUTPUT_DIR / "economist_articles.csv"

# Fetch RSS data
response = requests.get(URL, timeout=30)
response.raise_for_status()

feed = feedparser.parse(response.content)

if not feed.entries:
    raise ValueError(
        "No articles found. Please check the RSS response."
    )

# Extract article metadata
articles = []

for article in feed.entries:
    articles.append({
        "title": article.get("title", ""),
        "link": article.get("link", ""),
        "published": article.get("published", ""),
        "summary": article.get("summary", "")
    })

# Convert to DataFrame
df = pd.DataFrame(articles)

# Create data directory if needed
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Save Economist data separately
# ("utf-8-sig" adds a byte-order mark so the CSV opens correctly in Excel)
df.to_csv(
    OUTPUT_FILE,
    index=False,
    encoding="utf-8-sig"
)

print("Done!")
print("Data source: The Economist RSS")
print("Articles saved:", len(df))
print("Saved to:", OUTPUT_FILE)
print("\nFirst 5 articles:")
print(df[["title", "published"]].head().to_string(index=False))
