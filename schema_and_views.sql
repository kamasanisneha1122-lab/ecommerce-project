-- E-Commerce Return & Margin Analyzer
-- SQLite Schema & Margin Analysis View

DROP VIEW IF EXISTS vw_final_margin_data;

CREATE VIEW vw_final_margin_data AS
SELECT
    o.order_id,
    o.order_date,
    p.product_name,
    p.category,
    o.city,
    oi.quantity,
    -- Revenue & Cost calculations
    ROUND(oi.quantity * oi.unit_price, 2) AS gross_revenue,
    ROUND(COALESCE(oi.discount_amount, 0), 2) AS discount_amount,
    ROUND(oi.quantity * p.unit_cost, 2) AS total_cogs,
    ROUND(COALESCE(o.shipping_cost, 0), 2) AS shipping_cost,
    -- Return flags & costs
    CASE
        WHEN r.order_id IS NOT NULL THEN 1
        ELSE 0
    END AS is_returned,
    COALESCE(r.return_reason, 'Not Returned') AS return_reason,
    ROUND(COALESCE(r.return_shipping_cost, 0), 2) AS return_shipping_cost,
    -- Net Profit calculation
    ROUND(
        (oi.quantity * oi.unit_price)
        - COALESCE(oi.discount_amount, 0)
        - (oi.quantity * p.unit_cost)
        - COALESCE(o.shipping_cost, 0)
        - COALESCE(r.return_shipping_cost, 0),
        2
    ) AS net_profit
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
JOIN products p ON oi.product_id = p.product_id
LEFT JOIN returns r ON o.order_id = r.order_id;