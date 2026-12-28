"""Clean the raw charging station data."""
from pathlib import Path
import pandas as pd

DATA = Path(__file__).resolve().parents[1] / "data"

df = pd.read_csv(DATA / "charging_stations.csv")
clean = df.drop_duplicates().dropna(axis=1, how="all")
clean = clean.drop(columns=["phone"], errors="ignore")

for col in clean.select_dtypes(include="object").columns:
    clean[col] = clean[col].str.strip()

clean["last_updated"] = pd.to_datetime(clean["last_updated"], errors="coerce", utc=True)

print("Original:", df.shape, "Cleaned:", clean.shape)
print((clean.isnull().mean() * 100).round(2).sort_values(ascending=False))
clean.to_csv(DATA / "ev_charging_cleaned.csv", index=False)
