# src/step_01_validate_raw.py

import pandas as pd
from config import RAW_CSV_PATH, COL_TIME, COL_SOLAR_RAD, COL_TEMP, COL_CLOUD

REQUIRED_COLS = [COL_TIME, COL_SOLAR_RAD, COL_TEMP, COL_CLOUD]

def main():
    df = pd.read_csv(RAW_CSV_PATH)

    # strip whitespace from column names (raw file may include trailing spaces)
    df.columns = df.columns.str.strip()

    print("\nRaw file loaded:", RAW_CSV_PATH)
    print("Rows:", len(df))
    print("Columns:", df.columns.tolist())

    missing = [c for c in REQUIRED_COLS if c not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns in raw CSV: {missing}")

    # Parse time
    df[COL_TIME] = pd.to_datetime(df[COL_TIME], errors="coerce")
    bad = df[COL_TIME].isna().sum()
    if bad > 0:
        print(f"Found {bad} rows with invalid time. You should remove or fix them.")
    else:
        print("All time values parsed correctly.")

    print("\nPreview:")
    print(df.head(5))

if __name__ == "__main__":
    main()