<<<<<<< HEAD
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
=======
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
>>>>>>> f0c800fd39e5199755b3d89d88bfd53d375180fa
print(df.isnull().sum())