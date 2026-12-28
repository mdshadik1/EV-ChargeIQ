"""Exploratory analysis of the cleaned data."""
from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv(Path(__file__).resolve().parents[1] / "data" / "ev_charging_cleaned.csv")

states = df["state"].value_counts().head(10)
operators = df["operator"].value_counts().head(10)
cities = df["city"].value_counts().head(10)
power = df.groupby("state")["max_power_kw"].mean().sort_values(ascending=False).head(10)

fig, axes = plt.subplots(2, 2, figsize=(16, 10))
for ax, data, title in zip(
    axes.flat,
    [states, operators, cities, power],
    ["Top 10 States", "Top 10 Operators", "Top 10 Cities", "Top 10 States by Average Power (kW)"],
):
    print(f"\n{title}\n{data}")
    data.sort_values().plot(kind="barh", ax=ax, title=title)
plt.tight_layout()
plt.show()

types = pd.Series({"AC Points": df["ac_points"].sum(), "DC Points": df["dc_points"].sum()})
dc = df.groupby("operator")["dc_points"].sum().sort_values(ascending=False).head(10)
connectors = (df["connectors"].dropna().str.split(r"[,;|]").explode()
              .str.strip().value_counts().head(10))

fig, axes = plt.subplots(2, 2, figsize=(15, 10))
types.plot(kind="bar", ax=axes[0, 0], title="AC vs DC Charging Points")
df["max_power_kw"].dropna().plot(kind="hist", bins=30, ax=axes[0, 1], title="Charging Power (kW)")
dc.sort_values().plot(kind="barh", ax=axes[1, 0], title="Top Operators by DC Points")
connectors.sort_values().plot(kind="barh", ax=axes[1, 1], title="Most Common Connectors")
plt.tight_layout()
plt.show()
