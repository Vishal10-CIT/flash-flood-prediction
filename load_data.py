import os
import requests
import pandas as pd

url = "https://archive-api.open-meteo.com/v1/archive?latitude=11.41&longitude=76.70&start_date=2015-01-01&end_date=2025-12-31&daily=precipitation_sum&timezone=Asia%2FKolkata"

# 1. Data edukkuradhu
response = requests.get(url, timeout=30)
response.raise_for_status()   # request fail aana inga error kaatum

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

# 6. CSV save
os.makedirs("data", exist_ok=True)
df.to_csv("data/rainfall.csv", index=False)
print("Saved!")