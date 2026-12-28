import os
import requests
import pandas as pd

url = "https://archive-api.open-meteo.com/v1/archive?latitude=11.41&longitude=76.70&start_date=2015-01-01&end_date=2025-12-31&daily=precipitation_sum&timezone=Asia%2FKolkata"

# 1. Data edukkuradhu
response = requests.get(url, timeout=30)
response.raise_for_status()

# 2. JSON -> Python dictionary
data = response.json()

# 3. "daily" data -> table
df = pd.DataFrame(data["daily"])
df["time"] = pd.to_datetime(df["time"])

# 4. Data check
print(df.head())
print("Shape:", df.shape)
print("Missing values:")
print(df.isnull().sum())
print("Duplicate dates:", df.duplicated(subset="time").sum())

# 5. Top 10 mazhai naal
print(df.nlargest(10, "precipitation_sum"))

# 6. Proxy flood label (50mm-ku mela = 1)
df["flood"] = (df["precipitation_sum"] > 50).astype(int)
print(df["flood"].value_counts())

# 7. News-based flood label
FLOOD_EVENTS = [
    ("2019-10-18", "2019-10-22"),
    ("2021-11-08", "2021-11-14"),
    ("2023-11-23", "2023-11-24"),
]
df["flood_news"] = 0
for start, end in FLOOD_EVENTS:
    df.loc[df["time"].between(start, end), "flood_news"] = 1
df["rain_3day"] = df["precipitation_sum"].rolling(window=3, min_periods=1).sum()
print(df["flood_news"].value_counts())
print(df[["time", "precipitation_sum", "rain_3day"]].head())

# 8. Elevation (single point, Ooty)
df["elevation_m"] = 2231.0
print(df[["time", "elevation_m"]].head())

# 9. CSV save
os.makedirs("data", exist_ok=True)
df.to_csv("data/rainfall.csv", index=False)
print(df[df["time"].between("2023-11-20", "2023-11-26")])
print("Saved!")