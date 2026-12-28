import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import recall_score, classification_report

df = pd.read_csv("data/rainfall.csv", parse_dates=["time"])

# Features (input)
X = df[["precipitation_sum", "rain_3day", "elevation_m"]]
y = df["flood_news"]

# Stratified split: flood days both train & test la irukkum
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42
)

model = LogisticRegression(class_weight="balanced")
model.fit(X_train, y_train)

y_pred = model.predict(X_test)
print(classification_report(y_test, y_pred, zero_division=0))
print("Recall:", recall_score(y_test, y_pred, zero_division=0))