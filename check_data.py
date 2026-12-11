"""Print a data-quality report for the collected RSS entries.

Step 2 of the pipeline. Reads ``data/economist_articles.csv`` and reports
missing values, empty fields, duplicate titles, the range of publication
dates and basic summary statistics. Read-only: no file is modified.

Usage:
    python check_data.py
"""

import pandas as pd

INPUT_FILE = "data/economist_articles.csv"

df = pd.read_csv(INPUT_FILE)

print("=" * 50)
print("THE ECONOMIST: DATA QUALITY REPORT")
print("=" * 50)

# 1. Dataset overview
print("\n1. Dataset overview")
print("Number of rows:", len(df))
print("Columns:", list(df.columns))

# 2. Missing values
print("\n2. Missing values")
for column in df.columns:
    missing = df[column].isna().sum()
    print("{}: {} missing".format(column, missing))

# 3. Empty titles and links
print("\n3. Empty fields")
empty_titles = df["title"].fillna("").str.strip().eq("").sum()
empty_links = df["link"].fillna("").str.strip().eq("").sum()

print("Empty titles:", empty_titles)
print("Empty links:", empty_links)

# 4. Duplicate titles (compared after trimming and lowercasing)
print("\n4. Duplicate titles")
normalized_titles = (
    df["title"]
    .fillna("")
    .str.strip()
    .str.lower()
)

duplicate_titles = normalized_titles.duplicated().sum()
print("Duplicate titles:", duplicate_titles)

# 5. Publication dates
print("\n5. Publication dates")
dates = pd.to_datetime(
    df["published"],
    errors="coerce",
    utc=True
)

print("Valid publication dates:", dates.notna().sum())
print("Invalid or missing dates:", dates.isna().sum())

if dates.notna().any():
    print("Earliest date:", dates.min())
    print("Latest date:", dates.max())

# 6. Summary length
print("\n6. Summary statistics")
summaries = df["summary"].fillna("").str.strip()
print("Empty summaries:", summaries.eq("").sum())
print("Average summary length (characters):",
      round(summaries.str.len().mean(), 1))

# 7. Sample records
print("\n7. Sample records")
print(df[["title", "published"]].head(5).to_string(index=False))

print("\nData quality check completed.")
