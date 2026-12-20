{{ config(materialized='table') }}

SELECT
    invoice_id,
    product_id,
    product_description,
    customer_id,
    invoice_date,
    DATE(invoice_date) AS sales_date,
    country,
    quantity,
    unit_price,
    total_amount,

    CASE
        WHEN invoice_id IS NULL
            OR quantity IS NULL
            OR unit_price IS NULL
            OR unit_price <= 0
            OR quantity = 0
            THEN 'INVALID'
        WHEN UPPER(invoice_id) LIKE 'C%'
            THEN 'CANCELLED'
        WHEN quantity < 0
            THEN 'RETURN'
        ELSE 'SALE'
    END AS transaction_type,

    CASE
        WHEN customer_id IS NULL
            THEN 'UNKNOWN'
        ELSE 'IDENTIFIED'
    END AS customer_status

FROM {{ ref('stg_retail_sales') }}