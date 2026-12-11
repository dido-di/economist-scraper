<h1 align="center">A Computational Analysis of <em>The Economist</em> Headlines</h1>

<p align="center">
  An exploratory Digital Humanities project that applies Python and Natural Language Processing (NLP)<br>
  to a small collection of headlines from <em>The Economist</em>'s RSS feed.
</p>

<p align="center">
  <img alt="Python 3.8+" src="https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white">
  <img alt="pandas 2.0.3" src="https://img.shields.io/badge/pandas-2.0.3-150458?logo=pandas&logoColor=white">
  <img alt="NLTK 3.9.1" src="https://img.shields.io/badge/NLTK-3.9.1-2E7D32">
  <img alt="spaCy 3.7.5" src="https://img.shields.io/badge/spaCy-3.7.5-09A3D5?logo=spacy&logoColor=white">
  <img alt="Matplotlib 3.7.5" src="https://img.shields.io/badge/Matplotlib-3.7.5-11557C">
  <img alt="Status: exploratory" src="https://img.shields.io/badge/status-exploratory-lightgrey">
</p>

---

## Table of Contents

1. [Project Overview](#1-project-overview)
2. [Research Questions](#2-research-questions)
3. [Dataset](#3-dataset)
4. [Methodology](#4-methodology)
5. [Results](#5-results)
6. [Limitations](#6-limitations)
7. [Project Structure](#7-project-structure)
8. [Installation and Usage](#8-installation-and-usage)
9. [Future Work](#9-future-work)

---

## 1. Project Overview

This project explores how computational methods can be used to examine English-language news headlines. It builds a small text corpus from *The Economist*'s RSS feed and applies text preprocessing, lemmatization, named entity recognition (NER), frequency analysis, and data visualization.

The project connects language studies with computational approaches to media and text analysis in Digital Humanities. Its aim is methodological rather than conclusive: to work through a complete, small-scale text-analysis pipeline and to look critically at what automated NLP tools get right and wrong on short texts.

| Aspect | Summary |
|---|---|
| **Material** | 300 RSS entries (headlines) from *The Economist* |
| **Methods** | Rule-based labelling · tokenization and stop-word filtering · POS-aware lemmatization · named entity recognition · frequency counts |
| **Tools** | Python · pandas · NLTK · spaCy · Matplotlib · Requests · feedparser |
| **Scope** | Exploratory; the results describe this sample only |

## 2. Research Questions

- Which words and themes occur frequently in the collected headlines?
- Which people, countries, regions, and organizations receive attention?
- What patterns can be identified through computational text analysis?
- What are the limitations of automated NLP tools when analyzing short headlines?

## 3. Dataset

| Property | Value |
|---|---|
| Source | *The Economist* RSS feed |
| URL | <https://www.economist.com/latest/rss.xml> |
| Records collected | 300 |
| Fields | `title`, `link`, `published`, `summary` |
| Text analysed | `title` only (the headline) |

The dataset is a limited collection of the RSS entries that were available at the time of collection. It is not a complete or representative corpus of all articles published by *The Economist*.

**What is included in this repository.** Only the two derived entity-frequency tables and the chart are tracked in `data/`. The raw RSS entries and the intermediate CSV files are not tracked (see `.gitignore`); they are created locally when the scripts are run. Because the feed changes continuously, a new run collects different headlines and will not reproduce the exact figures reported below.

## 4. Methodology

The pipeline consists of eight small scripts that are run in sequence. Each script reads the CSV file written by an earlier step.

```mermaid
flowchart TD
    RSS(["The Economist RSS feed"]) --> S1["<b>scraper.py</b><br/>collect title, link, date, summary"]
    S1 --> D1[("economist_articles.csv")]
    D1 --> S2["<b>check_data.py</b><br/>data-quality report"]
    D1 --> S3["<b>inspect_duplicates.py</b><br/>list repeated titles"]
    D1 --> S4["<b>classify_articles.py</b><br/>rule-based content labels"]
    S4 --> D2[("economist_articles_labeled.csv")]
    D2 --> S5["<b>preprocess.py</b><br/>clean, tokenize, remove stop words"]
    D2 --> S6["<b>lemmatize.py</b><br/>POS tagging + WordNet lemmatization"]
    D2 --> S7["<b>ner_analysis.py</b><br/>spaCy named entity recognition"]
    S5 --> D3[("economist_titles_processed.csv")]
    S6 --> D4[("economist_titles_lemmatized.csv")]
    S7 --> D5[("economist_ner_results.csv<br/>economist_ner_frequency.csv<br/>economist_ner_article_frequency.csv")]
    D5 --> S8["<b>visualize_ner.py</b><br/>bar chart of the top 15 entities"]
    S8 --> F1[/"top_15_entities.png"/]
```

| Step | Script | What it does |
|---|---|---|
| 1. Data collection | `scraper.py` | Retrieves the RSS feed with Requests, parses it with feedparser, and stores the title, link, publication date, and summary of each entry. `test_economist_rss.py` is a separate connectivity check. |
| 2. Data inspection | `check_data.py`, `inspect_duplicates.py` | Reports missing values, empty fields, the range of publication dates, and titles that occur more than once. Nothing is modified. |
| 3. Classification | `classify_articles.py` | Adds a provisional `content_type` label using simple rules on the title: `recurring_column` (for example "Business", "Politics"), `newsletter`, or `other_or_article`. Also flags repeated titles. |
| 4. Text preprocessing | `preprocess.py` | Lowercases each title, keeps only the letters a–z, splits on whitespace, and removes words from a small hand-written stop-word list as well as one-letter tokens. |
| 5. Lemmatization | `lemmatize.py` | Tags each word with its part of speech using NLTK, then reduces it to its base form with the NLTK WordNet lemmatizer. The part-of-speech tag tells the lemmatizer whether to treat a word as a noun, verb, adjective, or adverb. |
| 6. Named entity recognition | `ner_analysis.py` | Runs spaCy's `en_core_web_sm` model on the original (uncleaned) titles and records every entity with its label, such as `PERSON`, `GPE` (countries, cities, states), `LOC`, `ORG`, and `NORP` (nationalities and political or religious groups). |
| 7. Frequency analysis | `preprocess.py`, `lemmatize.py`, `ner_analysis.py` | Counts word and lemma frequencies, entity mentions, and the number of distinct articles in which each entity appears. |
| 8. Visualization | `visualize_ner.py` | Draws a bar chart of the 15 entities that appear in the most articles, using Matplotlib. |

Two details are worth stating explicitly:

- **Entities are reported as the model returned them.** Labels are not corrected by hand, and different surface forms of the same name are not merged.
- **Content labels are descriptive.** The labels added in step 3 are not used to filter records; the later steps process all 300 entries.

## 5. Results

These results are exploratory and apply only to the collected sample.

### 5.1 Corpus and vocabulary

| Measure | Value |
|---|---:|
| RSS entries collected | 300 |
| Lemmas after stop-word filtering (tokens) | 1,596 |
| Unique lemmas (types) | 959 |
| Entity mentions identified by spaCy | 329 |
| Distinct entity–label pairs | 166 |

The lemma counts are those printed by `lemmatize.py` when it was run on the collected sample. The entity counts can be checked against `data/economist_ner_frequency.csv`.

### 5.2 Named entities

AI, China, Britain, America, and Europe were among the most frequently extracted entities.

| Rank | Entity | spaCy label | Articles |
|---:|---|---|---:|
| 1 | AI | `ORG` | 24 |
| 2 | China | `GPE` | 21 |
| 3 | Britain | `GPE` | 14 |
| 3 | America | `GPE` | 14 |
| 5 | Europe | `LOC` | 11 |
| 6 | Donald Trump | `PERSON` | 9 |
| 7 | Ukraine | `GPE` | 7 |
| 7 | Nobel | `WORK_OF_ART` | 7 |
| 9 | Cuba | `GPE` | 6 |
| 10 | France | `GPE` | 5 |
| 10 | American | `NORP` | 5 |
| 10 | Israel | `GPE` | 5 |

Source: `data/economist_ner_article_frequency.csv`. In this sample the number of mentions and the number of distinct articles are the same for every entity, so the two frequency tables contain the same counts.

<p align="center">
  <img src="data/top_15_entities.png" alt="Horizontal bar chart of the 15 named entities that appear in the most headlines" width="760">
</p>

<p align="center">
  <em>Figure 1. The 15 named entities that appear in the most headlines, ranked by the number of distinct articles.<br>
  Labels in brackets are spaCy's own and have not been corrected. Ten entities appear in exactly three articles;<br>
  the chart shows the two that come first in the frequency table.</em>
</p>

### 5.3 Error inspection

Inspecting the output revealed contextual classification limitations. The most visible case is "AI": spaCy labelled it as an organization (`ORG`) in all 24 headlines in which it was extracted, although it refers to artificial intelligence in these headlines. The most frequent "entity" in the chart is therefore a topic rather than an organization, which shows why automatic labels need to be read critically before they are interpreted. Further examples are listed under [Limitations](#6-limitations).

## 6. Limitations

**Sample**

- The dataset is limited to 300 RSS entries and does not cover the full publication archive. The feed only lists the entries available at the moment of collection, so the sample reflects a short and arbitrary period.
- Frequency counts indicate prominence within this sample, not the overall importance of a topic or entity. Most entities are rare: 119 of the 166 entity–label pairs occur only once.

**Text**

- Headline-only analysis lacks the context available in full articles. Headlines are short and often elliptical or playful, which gives an NLP model little context to work with.
- The stop-word list is short and hand-written, and `preprocess.py` and `lemmatize.py` use slightly different lists, so their word counts are not directly comparable.

**Classification**

- Rule-based classification may not capture every editorial category accurately. The labels are provisional and were not used to exclude newsletters or recurring columns from the later steps. As a result, some newsletter names are counted as entities (for example "Checks and Balance", labelled `ORG`, three times).

**Named entity recognition**

- Automated NER may misclassify abbreviations and context-dependent expressions. Examples from `data/economist_ner_frequency.csv`: "AI" → `ORG` (24), "Binyamin Netanyahu" → `ORG` (2), "OpenAI" → `GPE` (1). Other labels are not obviously wrong but need interpretation, such as "Nobel" → `WORK_OF_ART` (7).
- Surface forms are not merged. "Donald Trump" and "Donald Trump’s" are counted as two different entities, and "America" (`GPE`) and "American" (`NORP`) are counted separately.
- `en_core_web_sm` is the smallest English spaCy model. Its output was inspected for a few entities but not systematically evaluated against manually annotated data, so no accuracy figure is reported.

**Reproducibility**

- The raw headlines are not included in this repository, and a new run of `scraper.py` collects a different set of entries. The scripts can be re-run end to end, but the figures in this README can only be reproduced from the originally collected file.

## 7. Project Structure

```text
economist-scraper/
├── data/
│   ├── economist_ner_frequency.csv          # mentions per entity–label pair
│   ├── economist_ner_article_frequency.csv  # distinct articles per entity–label pair
│   └── top_15_entities.png                  # Figure 1
├── scraper.py               # 1. collect RSS entries
├── test_economist_rss.py    #    connectivity check for the RSS feed
├── check_data.py            # 2. data-quality report
├── inspect_duplicates.py    # 3. list repeated titles
├── classify_articles.py     # 4. rule-based content labels
├── preprocess.py            # 5. cleaning, tokenization, stop-word filtering
├── lemmatize.py             # 6. POS-aware lemmatization (NLTK)
├── ner_analysis.py          # 7. named entity recognition (spaCy)
├── visualize_ner.py         # 8. bar chart of the top 15 entities
├── requirements.txt         # pinned Python dependencies
└── README.md
```

Files written to `data/` when the scripts are run (not tracked in the repository):

| File | Written by | Content |
|---|---|---|
| `economist_articles.csv` | `scraper.py` | Raw RSS entries |
| `economist_articles_labeled.csv` | `classify_articles.py` | Entries with `is_repeated_title` and `content_type` |
| `economist_titles_processed.csv` | `preprocess.py` | Cleaned titles and filtered tokens |
| `economist_titles_lemmatized.csv` | `lemmatize.py` | Lemmas for each title |
| `economist_ner_results.csv` | `ner_analysis.py` | One row per entity mention |

## 8. Installation and Usage

### Requirements

- Python 3.8 or later (the pinned package versions in `requirements.txt` install and run under Python 3.8)
- pandas, NLTK, spaCy, Matplotlib, feedparser, and Requests

### Setup

```bash
# 1. Clone the repository
git clone https://github.com/dido-di/economist-scraper.git
cd economist-scraper

# 2. Create and activate a virtual environment (optional but recommended)
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# 3. Install the dependencies
pip install -r requirements.txt

# 4. Download the spaCy English model
python -m spacy download en_core_web_sm

# 5. Download the NLTK resources used by lemmatize.py
python -m nltk.downloader wordnet averaged_perceptron_tagger_eng
```

The development environment used spaCy 3.7.5 and `en_core_web_sm` 3.7.1.

### Running the analysis

Run the scripts from the repository root, in this order:

```bash
python test_economist_rss.py   # optional: check that the feed is reachable
python scraper.py              # 1. collect RSS entries
python check_data.py           # 2. data-quality report
python inspect_duplicates.py   # 3. list repeated titles
python classify_articles.py    # 4. add content labels
python preprocess.py           # 5. clean and tokenize
python lemmatize.py            # 6. lemmatize
python ner_analysis.py         # 7. named entity recognition
python visualize_ner.py        # 8. draw the chart
```

Notes:

- Each script depends on the CSV files written by the earlier steps.
- `scraper.py` downloads the feed as it is at that moment. Running the full sequence therefore **overwrites** the two frequency tables and the chart in `data/` with results for the newly collected headlines.
- To redraw the chart from the frequency table already in the repository, run only `python visualize_ner.py`. The script also opens the chart in a window; close it to finish.

## 9. Future Work

The following steps have **not** been carried out; they are possible directions for extending the project.

- Collect headlines over a longer period to obtain a larger and more balanced sample.
- Manually annotate a subset of headlines to measure how accurate the NER output is.
- Compare `en_core_web_sm` with a larger spaCy model on the same headlines.
- Merge different surface forms of the same entity (for example possessive forms) before counting.
- Use the content labels to analyse articles, newsletters, and recurring columns separately.
- Extend the analysis from headlines to the RSS summaries.

---

<p align="center">
  <sub>An independent learning and research project exploring computational approaches to language and media analysis in Digital Humanities.</sub>
</p>
