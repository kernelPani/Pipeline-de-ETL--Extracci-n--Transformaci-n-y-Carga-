-- stg_sales.sql
-- Modelo staging para limpiar los datos iniciales cargados por Polars
{{ config(materialized='view') }}

SELECT
    transaction_id,
    date,
    product_id,
    product_name,
    category,
    unit_price,
    quantity,
    total_amount,
    customer_id
FROM fact_sales
WHERE product_id IS NOT NULL 
  AND unit_price > 0
