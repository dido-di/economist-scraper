"""Lemmatize the headlines with NLTK, using part-of-speech tags.

Step 6 of the pipeline. Reads ``data/economist_articles_labeled.csv`` and,
for each title:

1. lowercases it and keeps only the letters a-z;
2. splits it into words on whitespace;
3. tags each word with its part of speech (``nltk.pos_tag``);
4. removes stop words and one-letter tokens;
5. reduces each remaining word to its lemma with the WordNet lemmatizer,
   passing the part of speech so that, for example, the verb form "has"
   is reduced to "have" and the plural noun "markets" to "market".

The lemmas are saved to ``data/economist_titles_lemmatized.csv`` and the
20 most frequent lemmas are printed.

Requires the NLTK resources ``wordnet`` and
``averaged_perceptron_tagger_eng`` (see the README for the download
command).

Usage:
    python lemmatize.py
"""

import re
from collections import Counter

import nltk
import pandas as pd
from nltk.corpus import wordnet
from nltk.stem import WordNetLemmatizer

INPUT_FILE = "data/economist_articles_labeled.csv"
OUTPUT_FILE = "data/economist_titles_lemmatized.csv"

# Load original labeled data
df = pd.read_csv(INPUT_FILE)

# Initialize lemmatizer
lemmatizer = WordNetLemmatizer()


# Stopwords
# (a slightly longer list than the one in preprocess.py)
stop_words = {
    "a", "an", "the", "and", "or", "but",
    "of", "to", "in", "on", "at", "by",
    "for", "from", "with", "as", "is", "are",
    "was", "were", "be", "been", "being",
    "it", "its", "this", "that", "these",
    "those", "what", "how", "why", "when",
    "where", "who", "which", "after", "before",
    "over", "under", "into", "about", "than",
    "may", "more", "some", "so", "could",
    "have", "will", "can", "his", "your", "up"
}


def get_wordnet_pos(tag):
    """Convert an NLTK (Penn Treebank) POS tag to a WordNet POS tag.

    Tags that are neither adjective, verb, noun nor adverb fall back to
    noun, which is also the WordNet lemmatizer's own default.
    """
    if tag.startswith("J"):
        return wordnet.ADJ

    elif tag.startswith("V"):
        return wordnet.VERB

    elif tag.startswith("N"):
        return wordnet.NOUN

    elif tag.startswith("R"):
        return wordnet.ADV

    else:
        return wordnet.NOUN


def process_title(title):
    """Return the list of lemmas for one headline."""
    # Lowercase
    title = str(title).lower()

    # Remove punctuation
    title = re.sub(r"[^a-z\s]", " ", title)

    # Tokenization
    words = title.split()

    # POS Tagging
    # (done before stop-word removal so the tagger sees the full headline)
    tagged_words = nltk.pos_tag(words)

    # Remove stopwords and perform POS-aware lemmatization
    processed = []

    for word, tag in tagged_words:

        if word not in stop_words and len(word) > 1:

            wordnet_pos = get_wordnet_pos(tag)

            lemma = lemmatizer.lemmatize(
                word,
                pos=wordnet_pos
            )

            processed.append(lemma)

    return processed


# Apply NLP processing
df["lemmas"] = df["title"].apply(process_title)


# Count word frequencies
all_lemmas = []

for words in df["lemmas"]:
    all_lemmas.extend(words)

counter = Counter(all_lemmas)


print("=" * 50)
print("THE ECONOMIST: POS-AWARE LEMMATIZATION")
print("=" * 50)

print("\nTotal lemmas:", len(all_lemmas))
print("Unique lemmas:", len(counter))

print("\nTop 20 lemmas:")

for word, count in counter.most_common(20):
    print("{}: {}".format(word, count))


# Save results
df["lemmas_text"] = df["lemmas"].apply(
    lambda words: " ".join(words)
)

df.drop(columns=["lemmas"]).to_csv(
    OUTPUT_FILE,
    index=False,
    encoding="utf-8-sig"
)

print("\nSaved:", OUTPUT_FILE)
