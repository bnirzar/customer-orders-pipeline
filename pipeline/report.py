"""Write the per-country totals used by finance and the summary API."""
import csv

import psycopg
import yaml

QUERY = """
SELECT e.country,
       SUM(e.amount_gbp) AS total_gbp
FROM warehouse.enriched_orders e
GROUP BY e.country
"""

if __name__ == "__main__":
    cfg = yaml.safe_load(open("config.yaml"))
    with psycopg.connect(cfg["database"]["url"]) as conn:
        rows = conn.execute(QUERY).fetchall()
    with open(cfg["outputs"]["summary"], "w", newline="") as f:
        out = csv.writer(f)
        out.writerow(["country", "total_gbp"])
        out.writerows(rows)
