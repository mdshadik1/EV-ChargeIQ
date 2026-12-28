# ⚡ EV-ChargeIQ: India EV Charging Infrastructure Analysis

End-to-end analysis of **28,551 EV charging station records** in India using **Python, MySQL and Tableau**.

**Live dashboards:** [Overview](https://public.tableau.com/app/profile/asif.ansari3304/viz/EV-ChargeIQ-Analytics/Dashboard1) · [Operators and speed](https://public.tableau.com/app/profile/asif.ansari3304/viz/EV-ChargeIQ-Analytics/Dashboard2)

## Dashboards
### Overview
![Station map, total stations, state-wise and city-wise charts](images/dashboard_overview.png)

### Operators and charging speed
![Operator ranking, AC vs DC points and speed distribution](images/dashboard_operators.png)

## Questions answered
- Which states, cities and operators have the most stations?
- How do AC and DC charging points compare across operators?
- How are stations split by charging speed?
- How complete is the data?

## Project metrics
| Metric | Value |
|---|---|
| Station records analysed | 28,551 |
| Largest state | Maharashtra: 4,014 (14.1%) |
| Top 4 states (Maharashtra, Karnataka, Tamil Nadu, Uttar Pradesh) | 11,747 (41.1%) |
| Largest operator | ChargeZone: 8,019 (28.1%) |
| Share held by top 10 operators | 23,411 (82.0%) |
| Records with unknown charging speed | 14,598 (51.1%) |

### Charging speed (13,953 records with known power)
| Category | Rule | Stations | Share of known |
|---|---|---|---|
| Slow | below 7 kW | 3,320 | 23.8% |
| Medium | 7 to below 50 kW | 6,872 | 49.3% |
| Fast | 50 kW and above | 3,761 | 27.0% |

## Key findings
- Stations are concentrated: four states hold about 41% of all records.
- ChargeZone leads by station count, with more than twice as many as Ather.
- Operator mixes differ: HPCL eCharge and eDrive BPCL points are mostly DC, while ChargeZone has more AC than DC.
- Data quality is a major limit: about half the records lack charging power.

## What I did
1. **Python (pandas, Matplotlib):** profiled, cleaned and explored the data.
2. **MySQL:** loaded the cleaned data, wrote business queries and built the `ev_dashboard` view.
3. **Tableau Public:** built maps, rankings and comparisons into two dashboards.

## Impact
The project turns raw station records into a view that can help compare coverage by state and operator, and shows which data gaps to fix before making infrastructure decisions.

## Repository structure
```
scripts/   01 clean, 02 explore, 03 load to MySQL, 04 export
sql/       analysis queries and dashboard view
images/    dashboard screenshots
data/      put charging_stations.csv here (not committed)
```

## How to run
```bash
pip install -r requirements.txt
python scripts/01_clean_data.py
python scripts/02_eda.py
```
Then create the `ev_chargeiq` database and a `charging_stations` table whose columns match `data/ev_charging_cleaned.csv`, and run:
```bash
python scripts/03_load_to_mysql.py
```
Run `sql/analysis.sql` in MySQL (it creates the view), then `python scripts/04_export_dashboard_data.py`.

## Limitations
- Speed is unknown for 51.1% of records.
- City is missing for many records (shown as `Null`, roughly a third).
- City names are not standardised (for example, Delhi and New Delhi appear separately).
- Ather and Bolt.Earth show almost no AC/DC points despite having many stations, so their mix cannot be compared.
- Counts describe this dataset, not necessarily every charger in India.

## Data source
India EV charging dataset (`india-ev-charging-dataset`). The data belongs to its original publisher.

## Author
**Asif Ansari** · [Tableau Public](https://public.tableau.com/app/profile/asif.ansari3304)
