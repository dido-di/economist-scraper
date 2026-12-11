"""Check that The Economist's RSS feed is reachable and can be parsed.

A quick connectivity check to run before ``scraper.py``. It prints the HTTP
status code, the content type, a short preview of the response, and the
first five headlines. Nothing is written to disk.

Usage:
    python test_economist_rss.py
"""

import feedparser
import requests

# The Economist RSS feed
URL = "https://www.economist.com/latest/rss.xml"

try:
    response = requests.get(URL, timeout=20)

    print("HTTP status code:", response.status_code)
    print("Content-Type:", response.headers.get("Content-Type", ""))
    print("Response preview:")
    print(response.text[:200])

    if response.status_code == 200:
        feed = feedparser.parse(response.text)

        print("\nNumber of entries parsed:", len(feed.entries))

        for article in feed.entries[:5]:
            print("-", article.get("title", "(no title)"))

    else:
        print("\nRequest was not successful; skipping parsing.")

except requests.RequestException as error:
    print("Request failed:", error)
