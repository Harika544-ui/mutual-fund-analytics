import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/raw/mutual_fund_data.csv")

top_amc = df['AMC'].value_counts().head(10)

plt.figure(figsize=(10,5))
top_amc.plot(kind='bar')
plt.title("Top 10 Asset Management Companies")
plt.tight_layout()

plt.savefig("dashboard/top_amc_chart.png")

print("Chart Created Successfully")