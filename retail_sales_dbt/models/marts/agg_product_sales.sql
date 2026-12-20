{{ config(materialized='table') }}

SELECT
    product_id,
    COUNT(*) AS total_transaction_lines,
    COUNT(DISTINCT invoice_id) AS total_orders,
    COUNT(DISTINCT customer_id) AS unique_customers,
    SUM(quantity) AS total_units_sold,
    SUM(total_amount) AS total_sales

FROM {{ ref('fct_retail_sales') }}

WHERE transaction_type = 'SALE'

GROUP BY product_id