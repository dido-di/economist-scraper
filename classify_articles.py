"""Label each RSS entry with a provisional content type.

Step 4 of the pipeline. Reads ``data/economist_articles.csv`` and adds two
columns:

* ``is_repeated_title`` -- True if the same title occurs more than once.
* ``content_type`` -- ``recurring_column``, ``newsletter`` or
  ``other_or_article``, assigned by simple rules on the title.

The result is saved to ``data/economist_articles_labeled.csv``. The labels
are descriptive only: no record is removed, and the later steps process
all records.

Usage:
    python classify_articles.py
"""

import pandas as pd

INPUT_FILE = "data/economist_articles.csv"
OUTPUT_FILE = "data/economist_articles_labeled.csv"

df = pd.read_csv(INPUT_FILE)

# Identify repeated titles with different publication dates
title_counts = (
    df["title"]
    .fillna("")
    .str.strip()
    .str.lower()
    .value_counts()
)

df["title_normalized"] = (
    df["title"]
    .fillna("")
    .str.strip()
    .str.lower()
)

df["is_repeated_title"] = (
    df["title_normalized"].map(title_counts) > 1
)

# Flag likely recurring columns and newsletters.
# These are provisional labels, not definitive judgments.
recurring_patterns = [
    "business",
    "politics",
    "economic data, commodities and markets",
    "what to watch this week",
]

newsletter_pattern = "newsletter"

# Default label; overwritten below when a rule matches
df["content_type"] = "other_or_article"

# Recurring column: the whole title equals one of the known column names
df.loc[
    df["title_normalized"].isin(recurring_patterns),
    "content_type"
] = "recurring_column"

# Newsletter: the title contains the word "newsletter"
df.loc[
    df["title_normalized"].str.contains(
        newsletter_pattern, regex=False
    ),
    "content_type"
] = "newsletter"

# Save a separate labeled dataset
df.drop(columns=["title_normalized"]).to_csv(
    OUTPUT_FILE,
    index=False,
    encoding="utf-8-sig"
)

print("Classification completed!")
print("Number of records:", len(df))
print("\nContent types:")
print(df["content_type"].value_counts().to_string())

print("\nRecords with a repeated title:", df["is_repeated_title"].sum())
print("Saved to:", OUTPUT_FILE)
