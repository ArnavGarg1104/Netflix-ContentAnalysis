from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

OUT = Path("visualizations")
OUT.mkdir(parents=True, exist_ok=True)

def basic_stats(df: pd.DataFrame) -> dict:
    return {
        "total_rows": len(df),
        "content_type_counts": df["content_type"].value_counts().to_dict() if "content_type" in df else {},
        "date_min": str(df["release_date"].min().date()) if "release_date" in df and df["release_date"].notna().any() else None,
        "date_max": str(df["release_date"].max().date()) if "release_date" in df and df["release_date"].notna().any() else None,
    }

def plot_content_type_viewership(df: pd.DataFrame) -> None:
    if "content_type" not in df or "hours_viewed" not in df:
        return
    agg = df.groupby("content_type")["hours_viewed"].sum().sort_values(ascending=False)
    ax = agg.plot(kind="bar", color=["skyblue", "salmon"], figsize=(7, 4),
                  title="Total Viewership by Content Type (2024)")
    ax.set_xlabel("Content Type")
    ax.set_ylabel("Total Hours Viewed (in billions)")
    plt.tight_layout()
    plt.savefig(OUT / "content_type_viewership.png", dpi=200)
    plt.close()

def plot_monthly_viewership(df: pd.DataFrame) -> None:
    if "release_month" not in df or "hours_viewed" not in df:
        return
    monthly = df.groupby("release_month")["hours_viewed"].sum()
    ax = monthly.plot(kind="line", marker="o", color="blue", figsize=(8, 4),
                      title="Total Viewership by Month (2024)")
    ax.set_xlabel("Month")
    ax.set_ylabel("Total Hours Viewed (in billions)")
    ax.set_xticks(range(1, 13))
    ax.set_xticklabels(["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"])
    plt.tight_layout()
    plt.savefig(OUT / "monthly_viewership.png", dpi=200)
    plt.close()