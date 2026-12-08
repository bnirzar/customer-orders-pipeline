#!/usr/bin/env bash
# Load the raw orders file into the staging schema.
set -euo pipefail

DB_URL="postgres://etl@warehouse:5432/orders"
ORDERS_FILE="data/orders.csv"
REFUNDS_FILE="data/refunds.csv"

psql "$DB_URL" <<SQL
CREATE TABLE IF NOT EXISTS staging.orders_raw (
  order_id    text,
  customer_id text,
  amount      numeric,
  currency    text
);
TRUNCATE staging.orders_raw;
\copy staging.orders_raw (order_id, customer_id, amount, currency) FROM '$ORDERS_FILE' CSV HEADER
CREATE TABLE IF NOT EXISTS staging.refunds_raw (
  order_id      text,
  refund_amount numeric
);
TRUNCATE staging.refunds_raw;
\copy staging.refunds_raw (order_id, refund_amount) FROM '$REFUNDS_FILE' CSV HEADER
SQL

echo "orders and refunds loaded into staging"
