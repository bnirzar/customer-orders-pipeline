"""Enrich staged orders with customer country, a GBP amount and the GBP discount."""
import json

import psycopg
import yaml


def load_config(path="config.yaml"):
    with open(path) as f:
        return yaml.safe_load(f)


def load_customers(path):
    with open(path) as f:
        return json.load(f)


def load_orders(conn):
    rows = conn.execute(
        "SELECT order_id, customer_id, amount, currency, discount FROM staging.orders_raw"
    ).fetchall()
    return [
        {"order_id": r[0], "customer_id": r[1], "amount": r[2], "currency": r[3], "discount": r[4]}
        for r in rows
    ]


def save(conn, enriched):
    conn.execute(
        "CREATE TABLE IF NOT EXISTS warehouse.enriched_orders "
        "(order_id text, customer_id text, country text, amount_gbp numeric, discount_gbp numeric)"
    )
    for o in enriched:
        conn.execute(
            "INSERT INTO warehouse.enriched_orders (order_id, customer_id, country, amount_gbp, discount_gbp) "
            "VALUES (%s, %s, %s, %s, %s)",
            (o["order_id"], o["customer_id"], o["country"], o["amount_gbp"], o["discount_gbp"]),
        )


def enrich(orders, customers, fx):
    by_id = {c["customer_id"]: c for c in customers}
    for o in orders:
        c = by_id[o["customer_id"]]
        o["country"] = c["country"]
        o["amount_gbp"] = o["amount"] * fx[o["currency"]]
        o["discount_gbp"] = o["discount"] * fx[o["currency"]]
    return orders


if __name__ == "__main__":
    cfg = load_config()
    with psycopg.connect(cfg["database"]["url"]) as conn:
        orders = load_orders(conn)
        customers = load_customers(cfg["inputs"]["customers"])
        save(conn, enrich(orders, customers, cfg["fx_to_gbp"]))
