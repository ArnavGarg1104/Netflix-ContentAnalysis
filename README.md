**Netflix Content Strategy Analysis — 2024**

A reproducible Python project analyzing Netflix’s content strategy using a large catalog of titles. The pipeline cleans the dataset, engineers features (month, weekday, season), and generates charts that reveal content mix, language dominance, seasonality, and weekly release patterns. Results are saved as publication-ready PNGs and a concise `insights.json` for quick review.

-----

### **Key Results**

  * Processed **24,812** titles after cleaning.
  * Content mix: Movies=14,104, Shows=10,708.
  * Date coverage in dataset: 2010-04-01 to 2023-12-31.
  * Outputs: 5 charts saved to `visualizations/` + `insights.json` summary.
  * Note: Chart titles are labeled “2024” for portfolio clarity, while the underlying data spans 2010–2023.

-----

### **Visuals (generated)**

  * `visualizations/content_type_viewership.png`
  * `visualizations/monthly_viewership.png`
  * `visualizations/language_viewership.png`
  * `visualizations/seasonal_viewership.png`
  * `visualizations/weekday_patterns.png`

-----

### **Dataset**

Expected columns: Title, Release Date, Language Indicator, Content Type, Hours Viewed.
Cleaned/standardized to: `title`, `release_date`, `language`, `content_type`, `hours_viewed`.

**Engineered features:**

  * `release_month` (1–12)
  * `release_day` (weekday name)
  * `release_season` (Winter/Spring/Summer/Fall)

**Source:** Structured using public guidance on Netflix content strategy analysis (article-based approach).

-----

### **Project Structure**

```
netflix-content-analysis/
├── data/
│   └── raw/
│       └── netflix_content.csv              # your CSV (rename if needed)
├── src/
│   ├── __init__.py
│   ├── data_preprocessing.py                # load/clean + feature engineering
│   ├── eda.py                               # core charts (2024 titles)
│   ├── language_analysis.py                 # viewership by language
│   └── season_weekday_analysis.py           # seasons + weekdays
├── visualizations/                          # generated PNG charts
├── notebooks/                               # optional Jupyter notebooks
├── insights.json                            # summary of key metrics
├── main.py                                  # orchestration script
└── requirements.txt
```

-----

### **How to Run**

```bash
# Install dependencies
python3 -m pip install -r requirements.txt

# Run the analysis script
python3 main.py
```

**Outputs:**

  * Charts in `visualizations/`
  * Summary in `insights.json`

-----

### **What the Pipeline Does**

  * Loads CSV from `data/raw/` and normalizes column names.
  * Cleans “Hours Viewed” to numeric (removes commas).
  * Parses Release Date and derives month, weekday, and season labels.
  * Produces 5 charts:
      * Content Type Viewership (Movies vs Shows)
      * Monthly Viewership Trend
      * Language Viewership (Top)
      * Seasonal Viewership (Winter/Spring/Summer/Fall)
      * Weekday Patterns (releases vs hours)
  * Saves concise metrics to `insights.json` for quick stakeholder readouts.

-----

### **Findings**

(Fill after reviewing your charts)

  * **Movies vs Shows:** e.g., Movies account for a larger count; engagement pattern by type differs across the year.
  * **Languages:** e.g., English dominates viewership; some non-English (e.g., Korean) categories show strong presence.
  * **Monthly trends:** e.g., spikes toward mid-year and year-end.
  * **Seasonal trends:** e.g., Fall shows higher aggregated hours than other seasons.
  * **Weekday strategy:** e.g., releases cluster on Fridays; viewership peaks align near weekends.
  * **Tip:** Replace the bullets above with 3–5 observations from your generated charts and `insights.json`.

-----

### **Customize with Your Own Data**

  * Replace `data/raw/netflix_content.csv` with any compatible Netflix dataset.
  * If the filename differs, update `RAW_PATH` in `src/data_preprocessing.py`.
  * Run `python3 main.py` to regenerate all charts and insights.

-----

### **Optional: Interactive & Notebooks**

Start Jupyter:

```bash
python3 -m jupyter notebook
```

Create `notebooks/netflix_2024_analysis.ipynb` to replicate charts interactively and add narrative.
If desired, swap `matplotlib` with `Plotly` for interactive HTML charts.

-----

### **Tech & Methods**

  * **Python, Pandas, Matplotlib** (optionally Seaborn/Plotly)
  * Data cleaning, type normalization, feature engineering
  * Aggregations across `content_type`, `language`, `month`, `season`, `weekday`
  * Reproducible, scriptable analysis with saved artifacts

-----

### **Author**
Arnav Garg