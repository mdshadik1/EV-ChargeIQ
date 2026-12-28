"""Export the ev_dashboard view to CSV for Tableau."""
from getpass import getpass
from pathlib import Path
import mysql.connector
import pandas as pd

conn = mysql.connector.connect(host="localhost", user="root",
                               password=getpass("MySQL password: "), database="ev_chargeiq")
df = pd.read_sql("SELECT * FROM ev_dashboard", conn)
conn.close()

df.to_csv(Path(__file__).resolve().parents[1] / "data" / "ev_dashboard.csv", index=False)
print("Exported rows:", len(df))
