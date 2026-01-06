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


def scrape_premier_league():
    """
    Scrapes 2024-25 Premier League team information from Wikipedia.
    Safety: timeout, retry, error handling, data validation.
    """
    url = "https://en.wikipedia.org/wiki/2024%E2%80%9325_Premier_League"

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

    # === 3. TABLE SELECTION ===
    TABLE_INDEX = 1
    if len(tables) <= TABLE_INDEX:
        print(f"✗ Error: Page contains {len(tables)} tables, but index {TABLE_INDEX} was requested.")
        print("  → Wikipedia page may have been updated. Manual check required.")
        sys.exit(1)

    raw = tables[TABLE_INDEX]
    print(f"✓ Table {TABLE_INDEX} selected. Size: {raw.shape}")
    print("\nRaw table first 3 rows:")
    print(raw.head(3))

    # === 4. COLUMN CHECK ===
    # In some seasons, the Capacity column name can be Capacity[28], Capacity[29], etc.
    # So we find it dynamically.
    capacity_col = None
    for col in raw.columns:
        if str(col).startswith("Capacity"):
            capacity_col = col
            break

    required_cols = ["Team", "Location", "Stadium"]
    missing = [c for c in required_cols if c not in raw.columns]
    if missing or capacity_col is None:
        print(f"✗ Missing required columns: {missing}")
        print(f"  Found Capacity column: {capacity_col}")
        print(f"  Available columns: {list(raw.columns)}")
        print("  → Wikipedia table may have changed. Manual check required.")
        sys.exit(1)

    # === 5. CLEANING ===
    # Add the dynamic capacity column as well
    df = raw[required_cols + [capacity_col]].copy()
    df.rename(
        columns={
            "Team": "team",
            "Location": "location",
            "Stadium": "stadium",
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
    out_path = processed_dir / "premier_league_clubs_2024_25.csv"

    try:
        df.to_csv(out_path, index=False, encoding="utf-8")
        print(f"\n✓ Successfully saved: {out_path}")
    except Exception as e:
        print(f"✗ File save error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    scrape_premier_league()