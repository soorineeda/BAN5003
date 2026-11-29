SELECT
    p.product_category_name AS product_category,
    COUNT(DISTINCT oi.order_id) AS total_orders,
    ROUND(SUM(oi.price)::numeric, 2) AS total_revenue
FROM olist.orders AS o
JOIN olist.order_items AS oi
    ON o.order_id = oi.order_id
JOIN olist.products AS p
    ON oi.product_id = p.product_id
WHERE o.order_status = 'delivered'
    AND p.product_category_name IS NOT NULL
    AND TRIM(p.product_category_name) <> ''
GROUP BY p.product_category_name
ORDER BY total_revenue DESC;