import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

df = pd.read_csv(BASE_DIR / "data" / "raw" / "mutual_fund_data.csv")

print("Dataset Loaded Successfully!")

print(df[["Scheme_Name", "AMC", "NAV"]].head(5))
print("\nRisk Appetite")
print("1. Low")
print("2. Moderate")
print("3. High")

choice = input("\nEnter your choice (Low/Moderate/High): ").strip().lower()

if choice == "low":
    recommendations = df.sort_values("NAV", ascending=False).head(3)

elif choice == "moderate":
    recommendations = df.sort_values("Average_AUM_Cr", ascending=False).head(3)

elif choice == "high":
    recommendations = df.sort_values("NAV", ascending=False).tail(3)

else:
    print("Invalid Choice")
    exit()

print("\nTop Recommended Funds\n")

print(
    recommendations[
        ["Scheme_Name",
         "AMC",
         "NAV",
         "Average_AUM_Cr"]
    ]
)