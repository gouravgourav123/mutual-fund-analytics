import requests
import pandas as pd

schemes = {
    "SBI Bluechip": 119551,
    "ICICI Bluechip": 120503,
    "Nippon Large Cap": 118632,
    "Axis Bluechip": 119092,
    "Kotak Bluechip": 120841
}

data = []

for name, code in schemes.items():
    url = f"https://api.mfapi.in/mf/{code}"

    response = requests.get(url)

    if response.status_code == 200:
        result = response.json()

        latest = result["data"][0]

        data.append({
            "Scheme": name,
            "Code": code,
            "Date": latest["date"],
            "NAV": latest["nav"]
        })

        print(f"{name} fetched successfully")
    else:
        print(f"Error fetching {name}")

df = pd.DataFrame(data)

df.to_csv("data/raw/live_nav.csv", index=False)

print("\nSaved as data/raw/live_nav.csv")
print(df)