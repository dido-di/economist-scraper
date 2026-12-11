"""Plot the 15 named entities that appear in the most articles.

Step 8 of the pipeline. Reads ``data/economist_ner_article_frequency.csv``
(written by ``ner_analysis.py``), takes its first 15 rows and saves a
horizontal bar chart to ``data/top_15_entities.png``.

The chart shows the entities and labels exactly as spaCy produced them,
including labels that are wrong (for example "AI" tagged as ORG).

Usage:
    python visualize_ner.py
"""

import matplotlib.pyplot as plt
import pandas as pd

INPUT_FILE = "data/economist_ner_article_frequency.csv"
OUTPUT_FILE = "data/top_15_entities.png"

TOP_N = 15

# Chart style
BAR_COLOR = "#3B6EA5"
TEXT_COLOR = "#222222"
MUTED_COLOR = "#666666"
GRID_COLOR = "#DDDDDD"

# Load entity frequency data
df = pd.read_csv(INPUT_FILE)

print("Entity frequency data loaded!")
print(df.head())

# Select the top 15 entities
top_15 = df.head(TOP_N).copy()

# Show the spaCy label next to each entity, e.g. "AI (ORG)"
bar_labels = top_15["entity"] + "  (" + top_15["label"] + ")"

# Create a horizontal bar chart
fig, ax = plt.subplots(figsize=(10, 7))

bars = ax.barh(
    bar_labels,
    top_15["article_frequency"],
    color=BAR_COLOR,
    height=0.7
)

# Reverse the order so the highest value appears at the top
ax.invert_yaxis()

# Write the exact value at the end of each bar
for bar, value in zip(bars, top_15["article_frequency"]):
    ax.text(
        bar.get_width() + 0.3,
        bar.get_y() + bar.get_height() / 2,
        str(value),
        va="center",
        ha="left",
        fontsize=11,
        color=TEXT_COLOR
    )

# Add chart title and axis labels
ax.set_title(
    "Top 15 Named Entities in The Economist Headlines",
    fontsize=15,
    fontweight="bold",
    color=TEXT_COLOR,
    loc="left",
    pad=14
)

ax.set_xlabel(
    "Number of distinct articles mentioning the entity",
    fontsize=11,
    color=MUTED_COLOR,
    labelpad=8
)
ax.set_ylabel("")

# Light vertical grid behind the bars; no frame around the plot
ax.xaxis.grid(True, color=GRID_COLOR, linewidth=0.8)
ax.set_axisbelow(True)

for side in ["top", "right", "left"]:
    ax.spines[side].set_visible(False)
ax.spines["bottom"].set_color(GRID_COLOR)

ax.tick_params(axis="y", length=0, labelsize=11, labelcolor=TEXT_COLOR)
ax.tick_params(axis="x", color=GRID_COLOR, labelsize=10,
               labelcolor=MUTED_COLOR)

# Leave room on the right for the value labels
ax.set_xlim(0, top_15["article_frequency"].max() * 1.08)

# Note the data source and the model under the chart
fig.text(
    0.01, 0.01,
    "Source: The Economist RSS feed (headlines only). "
    "Entities and labels as returned by spaCy en_core_web_sm, uncorrected.",
    fontsize=9,
    color=MUTED_COLOR,
    ha="left",
    va="bottom"
)

# Adjust layout
fig.tight_layout(rect=(0, 0.04, 1, 1))

# Save the chart
fig.savefig(
    OUTPUT_FILE,
    dpi=300,
    bbox_inches="tight",
    facecolor="white"
)

# Display the chart
plt.show()

print("Chart saved successfully!")
