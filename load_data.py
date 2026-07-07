import pandas as pd
from sqlalchemy import create_engine

engine = create_engine("sqlite:///bluestock_mf.db")

df = pd.read_csv("data/raw/mutual_fund_data.csv")

df.to_sql(
    "mutual_funds",
    engine,
    if_exists="replace",
    index=False
)

print("Data Loaded Successfully")