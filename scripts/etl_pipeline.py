from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

print("Starting ETL Pipeline...\n")

csv_files = list(RAW_DIR.glob("*.csv"))

print(f"Found {len(csv_files)} CSV files.\n")

for file in csv_files:

    print(f"Processing {file.name}")

    df = pd.read_csv(file)

    df = df.drop_duplicates()

    df = df.dropna(how="all")

    output = PROCESSED_DIR / file.name

    df.to_csv(output,index=False)

    print(f"Saved {output.name}")

print("\nETL Completed Successfully!")
