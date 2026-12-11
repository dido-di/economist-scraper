"""List every RSS entry whose title appears more than once.

Step 3 of the pipeline. Titles are compared after trimming and lowercasing.
The output shows that repeated titles come from recurring weekly columns
(same title, different dates and links), which motivates the labels added
in ``classify_articles.py``. Read-only: no file is modified.

Usage:
    python inspect_duplicates.py
"""

import pandas as pd

INPUT_FILE = "data/economist_articles.csv"

df = pd.read_csv(INPUT_FILE)

# Normalize titles before comparing them
df["title_normalized"] = (
    df["title"]
    .fillna("")
    .str.strip()
    .str.lower()
)

# Select every row whose normalized title is duplicated
duplicates = df[
    df["title_normalized"].duplicated(keep=False)
].sort_values("title_normalized")

print("Records with a repeated title:", len(duplicates))
print("Distinct repeated titles:",
      duplicates["title_normalized"].nunique())

print("\nRepeated records:\n")

for title, group in duplicates.groupby("title_normalized"):
    print("-" * 70)
    print("Title:", group["title"].iloc[0])
    print("Number of records:", len(group))

    for _, row in group.iterrows():
        print("Date:", row["published"])
        print("Link:", row["link"])
