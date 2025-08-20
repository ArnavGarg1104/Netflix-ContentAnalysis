from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

OUT = Path("visualizations")
OUT.mkdir(parents=True, exist_ok=True)

def add_season(df: pd.DataFrame) -> pd.DataFrame:
    if "release_month" not in df.columns:
        return df
    def season(m):
        if m in (12, 1, 2):
            return "Winter"
        if m in (3, 4, 5):
            return "Spring"
        if m in (6, 7, 8):
            return "Summer"
        return "Fall"
    df["release_season"] = df["release_month"].apply(season)
    return df

def plot_seasonal_viewership(df: pd.DataFrame) -> None:
    if not {"release_season", "hours_viewed"}.issubset(df.columns):
        return
    order = ["Winter", "Spring", "Summer", "Fall"]
    agg = df.groupby("release_season")["hours_viewed"].sum().reindex(order)
    ax = agg.plot(
        kind="bar",
        color="orange",
        figsize=(7, 4),
        title="Total Viewership by Season (2024)"
    )
    ax.set_xlabel("Season")
    ax.set_ylabel("Total Hours Viewed (in billions)")
    plt.tight_layout()
    plt.savefig(OUT / "seasonal_viewership.png", dpi=200)
    plt.close()

def plot_weekday_patterns(df: pd.DataFrame) -> None:
    if not {"release_day", "hours_viewed"}.issubset(df.columns):
        return
    order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    releases = df["release_day"].value_counts().reindex(order)
    viewership = df.groupby("release_day")["hours_viewed"].sum().reindex(order)
    
    fig, ax1 = plt.subplots(figsize=(10, 5))
    ax1.bar(releases.index, releases.values, color="steelblue", alpha=0.6, label="Number of Releases")
    ax1.set_ylabel("Releases")
    
    ax2 = ax1.twinx()
    ax2.plot(viewership.index, viewership.values, color="red", marker="o", label="Hours Viewed")
    ax2.set_ylabel("Hours Viewed (in billions)")
    
    plt.title("Weekly Release Patterns vs Viewership (2024)")
    fig.tight_layout()
    plt.savefig(OUT / "weekday_patterns.png", dpi=200)
    plt.close()