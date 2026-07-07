<<<<<<< HEAD
import pandas as pd

df = pd.read_csv("data/raw/mutual_fund_data.csv")

total_codes = df["Scheme_Code"].nunique()

print("Total Scheme Codes:", total_codes)
=======
import pandas as pd

df = pd.read_csv("data/raw/mutual_fund_data.csv")

total_codes = df["Scheme_Code"].nunique()

print("Total Scheme Codes:", total_codes)
>>>>>>> f0c800fd39e5199755b3d89d88bfd53d375180fa
print("Validation Complete")