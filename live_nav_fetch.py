import requests
import pandas as pd

url = "https://api.mfapi.in/mf/125497"

response = requests.get(url)

if response.status_code == 200:
    data = response.json()

    print("Scheme Name:", data["meta"]["scheme_name"])

    nav_data = pd.DataFrame(data["data"])
    nav_data.to_csv("data/raw/hdfc_top100_nav.csv", index=False)

    print("NAV data saved successfully!")
else:
    print("Failed to fetch data")