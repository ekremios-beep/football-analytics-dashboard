import sys
from pathlib import Path
from typing import Dict, Optional

import pandas as pd

# ================== PATH SETTINGS ================== #

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_RAW = BASE_DIR / "data" / "raw"
DATA_PROCESSED = BASE_DIR / "data" / "processed"


# ================== HELPER FUNCTIONS ================== #

def ensure_file_exists(path: Path, description: str) -> None:
    """If file doesn't exist, raise a meaningful error and terminate the program."""
    if not path.exists():
        msg = f"[ERROR] {description} not found: {path}"
        print(msg)
        raise FileNotFoundError(msg)


def ensure_columns_exist(df: pd.DataFrame, required_cols, context: str) -> None:
    """If expected columns are missing, raise a meaningful error."""
    missing = [c for c in required_cols if c not in df.columns]
    if missing:
        msg = (
            f"[ERROR] Expected columns missing in {context}.\n"
            f"  Missing columns: {missing}\n"
            f"  Available columns: {list(df.columns)}"
        )
        print(msg)
        raise ValueError(msg)


# ================== MANUAL NAME MAPPING ================== #

MANUAL_NAME_MAP: Dict[str, str] = {
    # Bundesliga
    "augsburg": "fc augsburg",
    "bochum": "vfl bochum",
    "dortmund": "borussia dortmund",
    "eint frankfurt": "eintracht frankfurt",
    "freiburg": "sc freiburg",
    "gladbach": "borussia mönchengladbach",
    "heidenheim": "1 fc heidenheim",
    "hoffenheim": "tsg hoffenheim",
    "leverkusen": "bayer leverkusen",
    "st pauli": "fc st pauli",
    "stuttgart": "vfb stuttgart",
    "wolfsburg": "vfl wolfsburg",

    # La Liga
    "athletic club": "athletic bilbao",
    "betis": "real betis",

    # Ligue 1
    "paris s-g": "paris saint-germain",

    # Premier League
    "brighton": "brighton & hove albion",
    "manchester utd": "manchester united",
    "newcastle utd": "newcastle united",
    "nott'ham forest": "nottingham forest",
    "tottenham": "tottenham hotspur",
    "west ham": "west ham united",
    "wolves": "wolverhampton wanderers",

    # Serie A
    "inter": "internazionale",
    "milan": "ac milan",
}


def normalize_team_name(name: str, name_map: Optional[Dict[str, str]] = None) -> str:
    """
    Normalizes team name (lowercase, trim, remove dots, etc.).
    Optionally applies manual name mapping.
    """
    if not isinstance(name, str):
        name = str(name)

    s = name.lower().strip()
    s = s.replace(".", "")  # "St." etc.

    if name_map and s in name_map:
        s = name_map[s]

    return s


# ================== 1. PLAYER DATA & TEAM SUMMARY ================== #

def load_player_data() -> pd.DataFrame:
    """
    Reads the player data downloaded from Kaggle.
    File: players_data_light-2024_2025.csv
    """
    path = DATA_RAW / "players_data_light-2024_2025.csv"
    ensure_file_exists(path, "Player data (players_data_light-2024_2025.csv)")

    df = pd.read_csv(path)

    required_cols = [
        "Comp", "Squad",
        "MP", "Min", "Gls", "Ast", "G-PK", "PK", "PKatt",
        "CrdY", "CrdR",
        "xG", "xAG",
        "PrgC", "PrgP", "PrgR",
    ]
    ensure_columns_exist(df, required_cols, "Player data (Kaggle CSV)")

    # Only the leagues we're interested in:
    target_comps = [
        "eng Premier League",
        "de Bundesliga",
        "es La Liga",
        "it Serie A",
        "fr Ligue 1",
    ]
    df = df[df["Comp"].isin(target_comps)].copy()

    if df.empty:
        msg = "[ERROR] Filtered player data is empty. Expected league abbreviations not found in Comp column."
        print(msg)
        raise ValueError(msg)

    return df


def create_team_summary(df_players: pd.DataFrame) -> pd.DataFrame:
    """
    Creates team-level summary from player-level data.
    """
    group_cols = ["Comp", "Squad"]

    agg_dict = {
        "MP": "sum",
        "Min": "sum",
        "Gls": "sum",
        "Ast": "sum",
        "G-PK": "sum",
        "PK": "sum",
        "PKatt": "sum",
        "CrdY": "sum",
        "CrdR": "sum",
        "xG": "sum",
        "xAG": "sum",
        "PrgC": "sum",
        "PrgP": "sum",
        "PrgR": "sum",
    }

    df_team = df_players.groupby(group_cols, as_index=False).agg(agg_dict)

    # Goals - xG difference
    df_team["finishing_plus_minus"] = df_team["Gls"] - df_team["xG"]

    # Goals / xG per match (leave NaN if MP=0)
    mp_nonzero = df_team["MP"].replace(0, pd.NA)
    df_team["goals_per_match"] = df_team["Gls"] / mp_nonzero
    df_team["xg_per_match"] = df_team["xG"] / mp_nonzero

    # Simplify league name (Comp → LeagueName)
    league_name_map = {
        "eng Premier League": "Premier League",
        "de Bundesliga": "Bundesliga",
        "es La Liga": "La Liga",
        "it Serie A": "Serie A",
        "fr Ligue 1": "Ligue 1",
    }
    df_team["LeagueName"] = df_team["Comp"].map(league_name_map)

    if df_team["LeagueName"].isna().any():
        msg = "[WARNING] Some rows have NaN LeagueName. Comp values may differ from expected."
        print(msg)

    return df_team


# ================== 2. STADIUM DATA ================== #

def load_club_stadium_data() -> pd.DataFrame:
    """
    Reads club + stadium CSVs scraped from Wikipedia and combines them into a single table.
    """
    league_files = {
        "Premier League": DATA_PROCESSED / "premier_league_clubs_2024_25.csv",
        "Bundesliga": DATA_PROCESSED / "bundesliga_clubs_2024_25.csv",
        "La Liga": DATA_PROCESSED / "la_liga_clubs_2024_25.csv",
        "Serie A": DATA_PROCESSED / "serie_a_clubs_2024_25.csv",
        "Ligue 1": DATA_PROCESSED / "ligue_1_clubs_2024_25.csv",
    }

    frames = []
    for league_name, path in league_files.items():
        ensure_file_exists(path, f"{league_name} club+stadium data")
        df = pd.read_csv(path)
        required_cols = ["team", "location", "stadium", "capacity"]
        ensure_columns_exist(df, required_cols, f"{league_name} club+stadium data")
        df["LeagueName"] = league_name
        frames.append(df)

    clubs_all = pd.concat(frames, ignore_index=True)

    return clubs_all


def merge_team_with_stadium(df_team: pd.DataFrame, clubs_all: pd.DataFrame) -> pd.DataFrame:
    """
    Merges team summary table with stadium/city/capacity table.
    Fixes name mismatches using MANUAL_NAME_MAP.
    """
    # Normalize Kaggle side
    df_team = df_team.copy()
    clubs_all = clubs_all.copy()

    df_team["team_norm"] = df_team["Squad"].apply(
        lambda x: normalize_team_name(x, MANUAL_NAME_MAP)
    )

    # Normalize Wikipedia side
    clubs_all["team_norm"] = clubs_all["team"].apply(
        lambda x: normalize_team_name(x, None)
    )

    # Merge: on both team and league
    try:
        merged = pd.merge(
            df_team,
            clubs_all[["team_norm", "LeagueName", "stadium", "location", "capacity"]],
            on=["team_norm", "LeagueName"],
            how="left",
            validate="m:1",  # at most one club row per team-league
        )
    except pd.errors.MergeError as e:
        msg = f"[ERROR] Unexpected multiple matches during merge:\n{e}"
        print(msg)
        raise

    # Any unmatched teams?
    missing = merged[merged["stadium"].isna()]
    if not missing.empty:
        print("\n[WARNING] Teams with unmatched stadium data:")
        print(
            missing[["Comp", "Squad", "team_norm", "LeagueName"]]
            .drop_duplicates()
            .sort_values(["LeagueName", "Squad"])
            .to_string(index=False)
        )
    else:
        print("\n[OK] Stadium/city information successfully matched for all teams.")

    return merged


# ================== 3. MAIN PIPELINE ================== #

def run_full_pipeline() -> None:
    DATA_PROCESSED.mkdir(parents=True, exist_ok=True)

    print("1) Loading player data...")
    df_players = load_player_data()
    print(f"   Player row count: {len(df_players)}")

    print("2) Creating team summary...")
    df_team = create_team_summary(df_players)
    print(f"   Team count: {len(df_team)}")

    team_summary_path = DATA_PROCESSED / "team_summary_2024_25.csv"
    df_team.to_csv(team_summary_path, index=False, encoding="utf-8")
    print(f"   Saved: {team_summary_path}")

    print("3) Loading club + stadium data...")
    clubs_all = load_club_stadium_data()
    print(f"   Club row count: {len(clubs_all)}")

    print("4) Merging team summary with stadium data...")
    merged = merge_team_with_stadium(df_team, clubs_all)

    merged_path = DATA_PROCESSED / "all_leagues_team_with_stadium_2024_25.csv"
    merged.to_csv(merged_path, index=False, encoding="utf-8")
    print(f"   Saved: {merged_path}")


if __name__ == "__main__":
    try:
        run_full_pipeline()
    except Exception as e:
        print("\n[GENERAL ERROR] An error occurred while running analysis.py:")
        print(e)
        sys.exit(1)