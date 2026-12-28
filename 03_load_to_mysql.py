"""Load the cleaned CSV into an existing, empty MySQL table."""
from getpass import getpass
from pathlib import Path
import mysql.connector
import pandas as pd

df = pd.read_csv(Path(__file__).resolve().parents[1] / "data" / "ev_charging_cleaned.csv")
df["last_updated"] = pd.to_datetime(df["last_updated"], errors="coerce", utc=True).dt.strftime("%Y-%m-%d %H:%M:%S")

conn = mysql.connector.connect(host="localhost", user="root",
                               password=getpass("MySQL password: "), database="ev_chargeiq")
cursor = conn.cursor()
cursor.execute("SELECT COUNT(*) FROM charging_stations")
if cursor.fetchone()[0]:
    raise SystemExit("Table already has rows. Stopping to avoid duplicates.")

cols = ", ".join(f"`{c}`" for c in df.columns)
marks = ", ".join(["%s"] * len(df.columns))
query = f"INSERT INTO charging_stations ({cols}) VALUES ({marks})"

rows = [tuple(None if pd.isna(v) else (v.item() if hasattr(v, "item") else v) for v in row)
        for row in df.itertuples(index=False, name=None)]
for i in range(0, len(rows), 1000):
    cursor.executemany(query, rows[i:i + 1000])
    conn.commit()

cursor.execute("SELECT COUNT(*) FROM charging_stations")
print("Imported rows:", cursor.fetchone()[0])
cursor.close()
conn.close()
