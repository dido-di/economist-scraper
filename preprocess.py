"""Clean and tokenize the headlines, then count word frequencies.

Step 5 of the pipeline. Reads ``data/economist_articles_labeled.csv``,
lowercases each title, keeps only the letters a-z, splits on whitespace and
removes stop words and one-letter tokens. This is the baseline word count
without lemmatization; compare it with the output of ``lemmatize.py``.

The cleaned title and the remaining tokens are saved to
``data/economist_titles_processed.csv``.

Usage:
    python preprocess.py
"""

import re
from collections import Counter
from pathlib import Path

import pandas as pd

INPUT_FILE = "data/economist_articles_labeled.csv"
OUTPUT_FILE = Path("data/economist_titles_processed.csv")

# Load the labeled Economist dataset
df = pd.read_csv(INPUT_FILE)

# Normalize titles
df["title_clean"] = (
    df["title"]
    .fillna("")
    .str.lower()
    .str.strip()
)

# Keep English letters and spaces
df["title_clean"] = df["title_clean"].apply(
    lambda text: re.sub(r"[^a-z\s]", " ", text)
)

# Remove extra whitespace
df["title_clean"] = df["title_clean"].apply(
    lambda text: re.sub(r"\s+", " ", text).strip()
)

# Basic English stopword list
# (lemmatize.py uses a slightly longer list, so the two outputs are not
# filtered identically)
stop_words = {
    "a", "an", "the", "and", "or", "but",
    "of", "to", "in", "on", "at", "by",
    "for", "from", "with", "as", "is", "are",
    "was", "were", "be", "been", "being",
    "it", "its", "this", "that", "these",
    "those", "what", "how", "why", "when",
    "where", "who", "which", "after", "before",
    "over", "under", "into", "about", "than",
    "may", "more", "some", "so"
}


def tokenize_and_filter(text):
    """Split a cleaned title on whitespace and drop stop words."""
    words = text.split()
    return [
        word for word in words
        if word not in stop_words and len(word) > 1
    ]


df["tokens"] = df["title_clean"].apply(tokenize_and_filter)

# Count word frequencies
all_words = []

for tokens in df["tokens"]:
    all_words.extend(tokens)

word_counts = Counter(all_words)

print("=" * 50)
print("THE ECONOMIST: TITLE NLP PREPROCESSING")
print("=" * 50)

print("\nNumber of records:", len(df))
print("Total tokens after filtering:", len(all_words))
print("Unique words:", len(word_counts))

print("\nTop 20 words:")
for word, count in word_counts.most_common(20):
    print("{}: {}".format(word, count))

# Save processed data
df["tokens_text"] = df["tokens"].apply(
    lambda tokens: " ".join(tokens)
)

df.drop(columns=["tokens"]).to_csv(
    OUTPUT_FILE,
    index=False,
    encoding="utf-8-sig"
)

print("\nProcessed data saved to:", OUTPUT_FILE)
