from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

OUT = Path("visualizations")
OUT.mkdir(parents=True, exist_ok=True)

def plot_language_viewership(df: pd.DataFrame, top_n: int = 15) -> None:
    if not {"language", "hours_viewed"}.issubset(df.columns):
        return
    agg = df.groupby("language")["hours_viewed"].sum().sort_values(ascending=False).head(top_n)
    ax = agg.plot(
        kind="bar",
        color="lightcoral",
        figsize=(10, 5),
        title=f"Top {top_n} Languages by Viewership (2024)"
    )
    ax.set_xlabel("Language")
    ax.set_ylabel("Total Hours Viewed (in billions)")
    plt.tight_layout()
    plt.savefig(OUT / "language_viewership.png", dpi=200)
    plt.close()