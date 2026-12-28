USE ev_chargeiq;

SELECT COUNT(*) AS total_stations FROM charging_stations;

-- 1. States with the most stations
SELECT state, COUNT(*) AS total_stations
FROM charging_stations WHERE state IS NOT NULL
GROUP BY state ORDER BY total_stations DESC LIMIT 10;

-- 2. Largest operator networks
SELECT operator, COUNT(*) AS total_stations
FROM charging_stations WHERE operator IS NOT NULL
GROUP BY operator ORDER BY total_stations DESC LIMIT 10;

-- 3. States with the highest charging capacity
SELECT state, ROUND(SUM(max_power_kw), 2) AS total_capacity_kw
FROM charging_stations WHERE state IS NOT NULL AND max_power_kw IS NOT NULL
GROUP BY state ORDER BY total_capacity_kw DESC LIMIT 10;

-- 4. AC vs DC points by state
SELECT state, SUM(ac_points) AS total_ac_points, SUM(dc_points) AS total_dc_points
FROM charging_stations WHERE state IS NOT NULL
GROUP BY state ORDER BY total_dc_points DESC LIMIT 10;

-- 5. Cities with the most stations
SELECT city, state, COUNT(*) AS total_stations
FROM charging_stations WHERE city IS NOT NULL
GROUP BY city, state ORDER BY total_stations DESC LIMIT 10;

-- 6. Operators by average charging power
SELECT operator, COUNT(*) AS total_stations,
       ROUND(AVG(max_power_kw), 2) AS avg_power_kw,
       ROUND(MAX(max_power_kw), 2) AS highest_power_kw
FROM charging_stations WHERE operator IS NOT NULL AND max_power_kw IS NOT NULL
GROUP BY operator HAVING COUNT(*) >= 20
ORDER BY avg_power_kw DESC LIMIT 10;

-- 7. Average listed price by operator (first number found in the pricing text)
SELECT operator, COUNT(*) AS priced_stations,
       ROUND(AVG(CAST(REGEXP_SUBSTR(pricing, '[0-9]+(\\.[0-9]+)?') AS DECIMAL(10,2))), 2) AS avg_price
FROM charging_stations
WHERE operator IS NOT NULL AND pricing IS NOT NULL
  AND REGEXP_SUBSTR(pricing, '[0-9]+(\\.[0-9]+)?') IS NOT NULL
GROUP BY operator HAVING COUNT(*) >= 10
ORDER BY avg_price DESC LIMIT 10;

-- 8. Missing information
SELECT COUNT(*) AS total_records,
       SUM(name IS NULL) AS missing_name, SUM(operator IS NULL) AS missing_operator,
       SUM(city IS NULL) AS missing_city, SUM(pricing IS NULL) AS missing_pricing,
       SUM(max_power_kw IS NULL) AS missing_power, SUM(connectors IS NULL) AS missing_connectors
FROM charging_stations;

-- 9. Summary
SELECT COUNT(*) AS total_stations, COUNT(DISTINCT state) AS total_states,
       COUNT(DISTINCT operator) AS total_operators,
       ROUND(AVG(max_power_kw), 2) AS avg_charging_power_kw,
       SUM(ac_points) AS total_ac_points, SUM(dc_points) AS total_dc_points,
       COUNT(pricing) AS stations_with_pricing
FROM charging_stations;

-- 10. View used by Tableau
CREATE OR REPLACE VIEW ev_dashboard AS
SELECT name, operator, network, state, district, city, lat, lng,
       max_power_kw, ac_points, dc_points, n_points, access, pricing,
       CASE
           WHEN max_power_kw < 7 THEN 'Slow'
           WHEN max_power_kw < 50 THEN 'Medium'
           WHEN max_power_kw >= 50 THEN 'Fast'
           ELSE 'Unknown'
       END AS charging_category
FROM charging_stations;
