<<<<<<< HEAD
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/raw/mutual_fund_data.csv")

top_amc = df['AMC'].value_counts().head(10)

plt.figure(figsize=(10,5))
top_amc.plot(kind='bar')
plt.title("Top 10 Asset Management Companies")
plt.tight_layout()

plt.savefig("dashboard/top_amc_chart.png")

=======
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/raw/mutual_fund_data.csv")

top_amc = df['AMC'].value_counts().head(10)

plt.figure(figsize=(10,5))
top_amc.plot(kind='bar')
plt.title("Top 10 Asset Management Companies")
plt.tight_layout()

plt.savefig("dashboard/top_amc_chart.png")

>>>>>>> f0c800fd39e5199755b3d89d88bfd53d375180fa
print("Chart Created Successfully")