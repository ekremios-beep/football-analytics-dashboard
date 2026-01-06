import pandas as pd
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[1] / "data" / "processed"

files = [
    "premier_league_clubs_2024_25.csv",
    "bundesliga_clubs_2024_25.csv",
    "la_liga_clubs_2024_25.csv",
    "ligue_1_clubs_2024_25.csv",
    "serie_a_clubs_2024_25.csv",
    "team_summary_2024_25.csv",
    "all_leagues_team_with_stadium_2024_25.csv",
]

for fname in files:
    path = DATA_DIR / fname
    if not path.exists():
        print(f"--- {fname} NOT FOUND ---")
        continue

    print(f"\n=== {fname} ===")
    df = pd.read_csv(path)

    # General info
    print(df.head(2))
    print(df.info())

    # If stadium / city columns exist, check NaN values
    for col in ["stadium", "location", "capacity"]:
        if col in df.columns:
            nan_count = df[col].isna().sum()
            print(f"NaN count ({col}): {nan_count}")