import pandas as pd

df = pd.read_csv("data/raw/mutual_fund_data.csv")

print("\nUnique Fund Houses (AMC):")
print(df["AMC"].nunique())

print("\nFirst 20 Fund Houses:")
print(df["AMC"].unique()[:20])

print("\nScheme Types:")
print(df["Scheme_Type"].unique())

print("\nScheme Categories:")
print(df["Scheme_Category"].unique())

print("\nTotal Schemes:")
print(df["Scheme_Code"].nunique())