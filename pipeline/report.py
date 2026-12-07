"""Write the per-country summary used by finance and the summary API."""
import csv

import psycopg
import yaml

QUERY = """
SELECT e.country,
       SUM(e.amount_gbp) AS total_gbp,
       SUM(e.discount_gbp) AS total_discount_gbp,
       SUM(e.amount_gbp - e.discount_gbp) AS net_gbp,
       COUNT(*) FILTER (WHERE r.risk_band = 'HIGH') AS high_risk
FROM warehouse.enriched_orders e
JOIN warehouse.risk_scores r ON r.customer_id = e.customer_id
GROUP BY e.country
"""

if __name__ == "__main__":
    cfg = yaml.safe_load(open("config.yaml"))
    with psycopg.connect(cfg["database"]["url"]) as conn:
        rows = conn.execute(QUERY).fetchall()
    with open(cfg["outputs"]["summary"], "w", newline="") as f:
        out = csv.writer(f)
        out.writerow(["country", "total_gbp", "total_discount_gbp", "net_gbp", "high_risk"])
        out.writerows(rows)
