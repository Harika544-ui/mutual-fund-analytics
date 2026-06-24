import pandas as pd

df = pd.read_csv("data/raw/mutual_fund_data.csv")

total_codes = df["Scheme_Code"].nunique()

print("Total Scheme Codes:", total_codes)
print("Validation Complete")