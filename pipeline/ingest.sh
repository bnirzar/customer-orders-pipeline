#!/usr/bin/env bash
# Load the raw orders file into the staging schema.
set -euo pipefail

DB_URL="postgres://etl@warehouse:5432/orders"
ORDERS_FILE="data/orders.csv"

psql "$DB_URL" <<SQL
CREATE TABLE IF NOT EXISTS staging.orders_raw (
  order_id    text,
  customer_id text,
  amount      numeric,
  currency    text,
  discount    numeric
);
TRUNCATE staging.orders_raw;
\copy staging.orders_raw (order_id, customer_id, amount, currency, discount) FROM '$ORDERS_FILE' CSV HEADER
SQL

echo "orders loaded into staging.orders_raw"
