-- dm_product_performance.sql
-- Desempeño por producto
SELECT
    product_name,
    category,
    SUM(total_amount) as total_revenue,
    SUM(quantity) as total_quantity,
    COUNT(DISTINCT transaction_id) as orders_count
FROM {{ ref('stg_sales') }}
GROUP BY 1, 2
ORDER BY total_revenue DESC
