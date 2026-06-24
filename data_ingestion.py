import pandas as pd

# Load dataset
df = pd.read_csv("data/raw/mutual_fund_data.csv")

# Dataset information
print("Shape:", df.shape)
print("\nColumns:")
print(df.columns)

print("\nFirst 5 Rows:")
print(df.head())

print("\nMissing Values:")
print(df.isnull().sum())