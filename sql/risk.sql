-- Customers who spend more than the high-spend threshold (config.yaml risk.high_spend_gbp),
-- or who place more than 20 orders, are high risk.
DROP TABLE IF EXISTS warehouse.risk_scores;

CREATE TABLE warehouse.risk_scores AS
SELECT
  e.customer_id,
  CASE WHEN SUM(e.amount_gbp) > 5000 OR COUNT(e.order_id) > 20 THEN 'HIGH' ELSE 'LOW' END AS risk_band,
  SUM(e.amount_gbp) AS lifetime_spend_gbp,
  COUNT(e.order_id) AS order_count
FROM warehouse.enriched_orders AS e
GROUP BY e.customer_id;
