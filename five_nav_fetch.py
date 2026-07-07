<<<<<<< HEAD
import requests
import pandas as pd
import os

schemes = {
    "SBI_Bluechip": "119551",
    "ICICI_Bluechip": "120503",
    "Nippon_Large_Cap": "118632",
    "Axis_Bluechip": "119092",
    "Kotak_Bluechip": "120841"
}

os.makedirs("data/raw", exist_ok=True)

for name, code in schemes.items():
    url = f"https://api.mfapi.in/mf/{code}"

    response = requests.get(url)
    data = response.json()

    nav_data = data["data"]

    df = pd.DataFrame(nav_data)

    file_name = f"data/raw/{name}.csv"
    df.to_csv(file_name, index=False)

    print(f"Saved: {file_name}")

=======
import requests
import pandas as pd
import os

schemes = {
    "SBI_Bluechip": "119551",
    "ICICI_Bluechip": "120503",
    "Nippon_Large_Cap": "118632",
    "Axis_Bluechip": "119092",
    "Kotak_Bluechip": "120841"
}

os.makedirs("data/raw", exist_ok=True)

for name, code in schemes.items():
    url = f"https://api.mfapi.in/mf/{code}"

    response = requests.get(url)
    data = response.json()

    nav_data = data["data"]

    df = pd.DataFrame(nav_data)

    file_name = f"data/raw/{name}.csv"
    df.to_csv(file_name, index=False)

    print(f"Saved: {file_name}")

>>>>>>> f0c800fd39e5199755b3d89d88bfd53d375180fa
print("All 5 NAV files downloaded successfully!")