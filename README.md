# 🗺️ Geospatial Expansion Analysis

A Python & Pandas data analysis project that evaluates regional sales performance across 10 US cities, identifies high-demand markets with **no existing store presence**, and recommends the **top 3 expansion targets** ranked by sales potential.

---

## Table of Contents

- [Overview](#overview)
- [Key Findings & Recommendations](#key-findings--recommendations)
- [Dataset Overview](#dataset-overview)
- [How It Works](#how-it-works)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Installation & Setup](#installation--setup)
- [Usage](#usage)
- [Output](#output)
- [Possible Enhancements](#possible-enhancements)

---

## Overview

Choosing where to open a new retail location requires balancing existing market coverage against unmet demand. **-geospatial-expansion-analysis** filters regional sales data by ZIP code, city, state, and store presence (`has_store`) to spotlight underserved regions and prioritize the highest-value expansion opportunities.

## Key Findings & Recommendations

- **Total regions analyzed:** 10
- **Regions with existing stores:** 7
- **Regions without stores:** 3
- **Combined sales potential in storeless regions:** **\$358,000**

### Top 3 Recommended New Store Locations

| Rank | City | State | ZIP Code | Potential Sales |
| :---: | --- | :---: | :---: | ---: |
| 1 | **Seattle** | WA | 98101 | \$175,000 |
| 2 | **Phoenix** | AZ | 85001 | \$95,000 |
| 3 | **Denver** | CO | 80201 | \$88,000 |

## Dataset Overview

`geospatial_analysis.py` creates a structured Pandas DataFrame with 10 US metropolitan regions:

| Column | Type | Description |
| --- | --- | --- |
| `zip_code` | String | Regional ZIP code |
| `state` | String | Two-letter US state abbreviation |
| `city` | String | City name |
| `sales` | Integer | Regional sales figure (USD) |
| `has_store` | Integer (`0`/`1`) | `1` if a store already exists, `0` otherwise |

## How It Works

1. Constructs a Pandas DataFrame containing sales and store-presence data for 10 cities (`Los Angeles`, `New York`, `Chicago`, `Houston`, `Phoenix`, `Atlanta`, `Seattle`, `Boston`, `Miami`, `Denver`).
2. Filters to regions where `has_store == 0` and sorts them in descending order of `sales`.
3. Prints the underserved areas and selects the top 3 (`head(3)`) as recommended expansion targets.
4. Exports the dataset to `geospatial_analysis.csv` and outputs a formatted summary.

## Tech Stack

| Component | Technology |
| --- | --- |
| Language | Python |
| Data Analysis | Pandas |
| Output Format | Console report & CSV (`geospatial_analysis.csv`) |

## Project Structure

```text
-geospatial-expansion-analysis/
├── README.md                 # Project documentation
└── geospatial_analysis.py    # Regional filtering, ranking, summary, and CSV export
```

## Prerequisites

- Python 3.8+
- `pandas`

## Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/thippireddysamyukta/-geospatial-expansion-analysis.git
   cd -geospatial-expansion-analysis
   ```

2. **(Optional) Create a virtual environment:**
   ```bash
   python -m venv .venv
   # Windows (PowerShell)
   .venv\Scripts\Activate.ps1
   # macOS / Linux
   source .venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install pandas
   ```

## Usage

Run the analysis script:

```bash
python geospatial_analysis.py
```

The console will display:
- All areas currently lacking a store
- The top 3 recommended new store locations with sales figures
- An executive summary of total regions, covered vs. uncovered counts, and combined potential sales

## Output

- **`geospatial_analysis.csv`** — Saved locally containing all 10 analyzed regions and columns.

*(Note: A `requirements.txt` file is not included in the repository—install `pandas` directly via `pip`.)*

## Possible Enhancements

- Incorporate latitude/longitude coordinates and visualize store coverage vs. demand on an interactive map (e.g., Folium or Plotly).
- Read regional data dynamically from external CSV/SQL sources.
- Weight expansion rankings by additional factors such as population density, competition, or real-estate cost.
