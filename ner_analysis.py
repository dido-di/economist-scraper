"""Extract named entities from the headlines with spaCy and count them.

Step 7 of the pipeline. Reads ``data/economist_articles_labeled.csv``, runs
spaCy's ``en_core_web_sm`` model on every title and writes three files:

* ``data/economist_ner_results.csv`` -- one row per entity mention
  (title, link, entity text, entity label).
* ``data/economist_ner_frequency.csv`` -- number of mentions for each
  (entity, label) pair.
* ``data/economist_ner_article_frequency.csv`` -- number of distinct
  articles (by link) in which each (entity, label) pair appears.

It also prints the headlines behind a few entities whose labels look
questionable ("AI", "Nobel", "Europe") so they can be checked by hand.

Entities are counted exactly as spaCy returns them: the labels are not
corrected, and variants of the same name are not merged.

Usage:
    python ner_analysis.py
"""

from collections import Counter

import pandas as pd
import spacy

INPUT_FILE = "data/economist_articles_labeled.csv"
RESULTS_FILE = "data/economist_ner_results.csv"
FREQUENCY_FILE = "data/economist_ner_frequency.csv"
ARTICLE_FREQUENCY_FILE = "data/economist_ner_article_frequency.csv"

SPACY_MODEL = "en_core_web_sm"

# Entities whose labels are inspected by hand
check_entities = ["AI", "Nobel", "Europe"]

# Load the Economist dataset
df = pd.read_csv(INPUT_FILE)

# Load the English NLP model
nlp = spacy.load(SPACY_MODEL)

print("Total articles:", len(df))
print("Dataset loaded successfully!")

# Create an empty list to store NER results
ner_results = []

# Process each article title
for index, row in df.iterrows():

    title = str(row["title"])

    # Apply spaCy NLP pipeline
    doc = nlp(title)

    # Extract named entities
    for ent in doc.ents:

        ner_results.append({
            "title": title,
            "link": row["link"],
            "entity": ent.text,
            "label": ent.label_
        })

print("NER analysis completed!")
print("Total entities found:", len(ner_results))

# Convert NER results into a DataFrame
ner_df = pd.DataFrame(ner_results)

# Save NER results
ner_df.to_csv(
    RESULTS_FILE,
    index=False,
    encoding="utf-8-sig"
)

print("NER results saved successfully!")

# Count entity frequencies
# (the same text with two different labels is counted as two entities)
entity_counts = Counter(
    zip(ner_df["entity"], ner_df["label"])
)

# Create a frequency table
frequency_data = []

for (entity, label), count in entity_counts.most_common():
    frequency_data.append({
        "entity": entity,
        "label": label,
        "frequency": count
    })

frequency_df = pd.DataFrame(frequency_data)

# Save frequency results
frequency_df.to_csv(
    FREQUENCY_FILE,
    index=False,
    encoding="utf-8-sig"
)

print("Entity frequency analysis completed!")
print("\nTop 20 entities:")

print(frequency_df.head(20).to_string(index=False))

# Inspect potentially incorrect entities
for entity in check_entities:

    print("\n" + "=" * 50)
    print("Checking entity:", entity)
    print("=" * 50)

    examples = ner_df[ner_df["entity"] == entity]

    for _, row in examples.iterrows():
        print("Title:", row["title"])
        print("Label:", row["label"])

# Count unique articles using article links
article_frequency = (
    ner_df.groupby(["entity", "label"])["link"]
    .nunique()
    .reset_index(name="article_frequency")
)

article_frequency = article_frequency.sort_values(
    by="article_frequency",
    ascending=False
)

article_frequency.to_csv(
    ARTICLE_FREQUENCY_FILE,
    index=False,
    encoding="utf-8-sig"
)

print("\nTop 20 entities by article frequency:")
print(article_frequency.head(20).to_string(index=False))
