# customer-orders-pipeline

Run order: `pipeline/ingest.sh`, `pipeline/enrich.py`, `sql/risk.sql`, `pipeline/report.py`, then start `api/summary.ts`.

Nightly job: load orders, enrich them with customer country and GBP amounts, score customer
risk, and publish a country summary as a CSV and an API.

    ./pipeline/ingest.sh && python pipeline/enrich.py && psql -f sql/risk.sql && python pipeline/report.py
