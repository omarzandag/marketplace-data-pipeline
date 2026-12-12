
import pandas as pd
from pathlib import Path

DATA_DIR = Path("data/raw")

print("=" * 60)
print("DATASET INSPECTION")
print("=" * 60)

csv_files = list(DATA_DIR.glob("*.csv"))

print(f"\nNumber of CSV files: {len(csv_files)}")

for file in sorted(csv_files):

    print("\n" + "-" * 60)
    print(f"FILE: {file.name}")

    # Read only a few rows to inspect the schema
    sample = pd.read_csv(file, nrows=5)

    print(f"\nColumns: {list(sample.columns)}")

    print("\nSample:")
    print(sample.head(3).to_string(index=False))

    # Count records without loading the entire file
    total_rows = 0

    for chunk in pd.read_csv(file, chunksize=100_000):
        total_rows += len(chunk)

    print(f"\nTotal records: {total_rows:,}")

print("\nInspection completed!")
