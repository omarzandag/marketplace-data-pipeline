
import pandas as pd
from pathlib import Path

DATA_DIR = Path("data/raw")

print("=" * 70)
print("OLIST DATASET PROFILE")
print("=" * 70)

for file in sorted(DATA_DIR.glob("*.csv")):

    print(f"\nFILE: {file.name}")
    print("-" * 50)

    df = pd.read_csv(file, nrows=1000)

    print(f"Columns: {len(df.columns)}")

    for column in df.columns:
        print(
            f"{column:<40} "
            f"{str(df[column].dtype):<12} "
            f"Nulls in sample: {df[column].isna().sum()}"
        )
