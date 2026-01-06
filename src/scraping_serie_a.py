import requests
import pandas as pd
from pathlib import Path
import time
import sys

# === CONSTANTS ===
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0 Safari/537.36"
    )
}

DATA_DIR = Path(__file__).resolve().parents[1] / "data"
TIMEOUT = 10      
MAX_RETRIES = 3
RETRY_DELAY = 2   


def scrape_serie_a():
    """
    Scrapes 2024-25 Serie A team information from Wikipedia.
    Safety: timeout, retry, error handling, data validation.
    """
    url = "https://en.wikipedia.org/wiki/2024%E2%80%9325_Serie_A"

    # === 1. REQUEST (retry + timeout + error handling) ===
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            print(f"[Attempt {attempt}/{MAX_RETRIES}] Fetching {url}...")
            resp = requests.get(url, headers=HEADERS, timeout=TIMEOUT)
            resp.raise_for_status()
            print(f"✓ HTTP {resp.status_code} - Success")
            break
        except requests.exceptions.Timeout:
            print(f"✗ Timeout error (>{TIMEOUT}s)")
            if attempt < MAX_RETRIES:
                print(f"  Retrying in {RETRY_DELAY}s...")
                time.sleep(RETRY_DELAY)
            else:
                print("✗ Maximum retry attempts reached. Exiting.")
                sys.exit(1)
        except requests.exceptions.HTTPError as e:
            print(f"✗ HTTP Error: {e}")
            if resp.status_code == 403:
                print("  → 403 Forbidden: Wikipedia access may be blocked.")
            sys.exit(1)
        except requests.exceptions.RequestException as e:
            print(f"✗ Connection error: {e}")
            sys.exit(1)

    # === 2. HTML PARSE ===
    try:
        tables = pd.read_html(resp.text)
        print(f"✓ Total {len(tables)} tables found.")
    except ValueError as e:
        print(f"✗ HTML parse error: {e}")
        print("  → No tables found on the page or the format may have changed.")
        sys.exit(1)

    # === 3. DYNAMIC TABLE SELECTION ===
    # Find the stadium table: the one that has Stadium AND Capacity AND (Team/Club)
    target_idx = None
    for i, tbl in enumerate(tables):
        cols = [str(c).lower() for c in tbl.columns]
        has_stadium = any("stadium" in c for c in cols)
        has_capacity = any("capacity" in c for c in cols)
        has_team_or_club = any(("team" in c) or ("club" in c) for c in cols)
        if has_stadium and has_capacity and has_team_or_club:
            target_idx = i
            print(f"✓ Suitable table found: index {i}")
            print(f"  Columns: {tbl.columns.tolist()}")
            break

    if target_idx is None:
        print("✗ No suitable stadium table found for Serie A.")
        print("  → Wikipedia page may have changed. Manual check required.")
        sys.exit(1)

    raw = tables[target_idx]
    print(f"✓ Table {target_idx} selected. Size: {raw.shape}")
    print("\nRaw table first 3 rows:")
    print(raw.head(3))

    # === 4. DYNAMIC COLUMN DETECTION ===
    cols = list(raw.columns)

    def find_col(*keywords):
        """Finds the column that contains any of the given keywords."""
        cols_lower = [str(c).lower() for c in cols]
        for kw in keywords:
            kw = kw.lower()
            for orig, lower in zip(cols, cols_lower):
                if kw in lower:
                    return orig
        return None

    team_col = find_col("team", "club")
    location_col = find_col("location", "city")
    stadium_col = find_col("stadium", "venue")
    capacity_col = find_col("capacity")

    missing = []
    if team_col is None:
        missing.append("team/club")
    if location_col is None:
        missing.append("location/city")
    if stadium_col is None:
        missing.append("stadium/venue")
    if capacity_col is None:
        missing.append("capacity")

    if missing:
        print(f"✗ Missing columns: {missing}")
        print(f"  Available columns: {cols}")
        print("  → Wikipedia table may have changed. Manual check required.")
        sys.exit(1)

    # === 5. CLEANING ===
    df = raw[[team_col, location_col, stadium_col, capacity_col]].copy()
    df.rename(
        columns={
            team_col: "team",
            location_col: "location",
            stadium_col: "stadium",
            capacity_col: "capacity_raw",
        },
        inplace=True,
    )

    # Capacity: convert to number
    df["capacity"] = (
        df["capacity_raw"]
        .astype(str)
        .str.replace(",", "", regex=False)
        .str.replace(r"\[.*?\]", "", regex=True)
        .str.extract(r"(\d+)", expand=False)
    )
    df["capacity"] = pd.to_numeric(df["capacity"], errors="coerce").astype("Int64")

    # Team and city: remove footnotes/parentheses
    for col in ["team", "location"]:
        df[col] = (
            df[col]
            .astype(str)
            .str.replace(r"\[.*?\]", "", regex=True)
            .str.replace(r"\(.*?\)", "", regex=True)
            .str.strip()
        )

    # Stadium: remove footnotes
    df["stadium"] = (
        df["stadium"]
        .astype(str)
        .str.replace(r"\[.*?\]", "", regex=True)
        .str.strip()
    )

    df = df[["team", "location", "stadium", "capacity"]]

    # === 6. DATA VALIDATION ===
    if df.empty:
        print("✗ DataFrame is empty after cleaning!")
        sys.exit(1)

    nan_count = df["capacity"].isna().sum()
    if nan_count > 0:
        print(f"⚠ Warning: {nan_count} teams have missing capacity (NaN).")
        print(df[df["capacity"].isna()][["team", "capacity_raw"]])

    print(f"\n✓ Cleaning completed. {len(df)} teams found.")
    print(df.head())

    # === 7. SAVING ===
    processed_dir = DATA_DIR / "processed"
    processed_dir.mkdir(parents=True, exist_ok=True)
    out_path = processed_dir / "serie_a_clubs_2024_25.csv"

    try:
        df.to_csv(out_path, index=False, encoding="utf-8")
        print(f"\n✓ Successfully saved: {out_path}")
    except Exception as e:
        print(f"✗ File save error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    scrape_serie_a()