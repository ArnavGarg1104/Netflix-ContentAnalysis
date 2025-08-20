from pathlib import Path
import pandas as pd
RAW_PATH = Path("data/raw/netflix_content.csv")

def load_and_clean_data(path: Path = RAW_PATH) -> pd.DataFrame:
    df = pd.read_csv(path)
    
    df.columns = [c.strip().replace(" ", "_") for c in df.columns]

    
    rename_map = {
    "Title": "title",
    "Release_Date": "release_date",
    "Language_Indicator": "language",
    "Content_Type": "content_type",
    "Hours_Viewed": "hours_viewed",
    
    "Release Date": "release_date",
    "Language Indicator": "language",
    "Content Type": "content_type",
    "Hours Viewed": "hours_viewed",
    }
    for old, new in rename_map.items():
        if old in df.columns:
            df.rename(columns={old: new}, inplace=True)

    
    if "hours_viewed" in df.columns:
        df["hours_viewed"] = (
            df["hours_viewed"]
            .astype(str)
            .replace(",", "", regex=True)
            .astype(float)
        )

    
    if "release_date" in df.columns:
        df["release_date"] = pd.to_datetime(df["release_date"], errors="coerce")
        df["release_month"] = df["release_date"].dt.month
        df["release_day"] = df["release_date"].dt.day_name()

    return df