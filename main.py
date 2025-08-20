from pathlib import Path
import json
from src.data_preprocessing import load_and_clean_data
from src.eda import basic_stats, plot_content_type_viewership, plot_monthly_viewership
from src.language_analysis import plot_language_viewership
from src.season_weekday_analysis import add_season, plot_seasonal_viewership, plot_weekday_patterns

def main():
    print("🎬 Netflix Content Strategy Analysis — 2024")

    # Load and clean data
    df = load_and_clean_data()
    
    # Derived features
    df = add_season(df)

    # Basic stats
    stats = basic_stats(df)
    print("Basic stats:", stats)

    # Visualizations
    plot_content_type_viewership(df)
    plot_monthly_viewership(df)
    plot_language_viewership(df)
    plot_seasonal_viewership(df)
    plot_weekday_patterns(df)

    # Insights JSON
    insights = {
        "content_type_counts": stats.get("content_type_counts", {}),
        "date_range_start": stats.get("date_min"),
        "date_range_end": stats.get("date_max"),
        "note": "Visuals saved to visualizations/, trends reflect 2024 labels.",
    }
    Path("insights.json").write_text(json.dumps(insights, indent=2))
    print("Saved charts to visualizations/ and insights.json")

if __name__ == "__main__":
    main()