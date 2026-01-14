-- dm_daily_sales.sql
-- Data Mart de ventas diarias para el Dashboard
SELECT
    date(date) as sale_date,
    category,
    SUM(total_amount) as daily_revenue,
    SUM(quantity) as items_sold,
    COUNT(DISTINCT transaction_id) as total_orders
FROM {{ ref('stg_sales') }}
GROUP BY 1, 2
ORDER BY 1 DESC
