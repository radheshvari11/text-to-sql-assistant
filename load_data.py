"""Run once: loads every CSV in data/ into a SQLite database (ecommerce.db)."""
import sqlite3
from pathlib import Path

import pandas as pd

DATA_DIR = Path("data")
DB_PATH = "ecommerce.db"


def main():
    csv_files = list(DATA_DIR.glob("*.csv"))
    if not csv_files:
        print("No CSV files found in data/. Add the Olist CSVs first.")
        return

    conn = sqlite3.connect(DB_PATH)
    for csv_file in csv_files:
        table = csv_file.stem.replace("olist_", "").replace("_dataset", "")
        df = pd.read_csv(csv_file)
        df.to_sql(table, conn, if_exists="replace", index=False)
        print(f"Loaded {table}: {len(df)} rows")
    conn.close()
    print("Done. Database created:", DB_PATH)


if __name__ == "__main__":
    main()
