{{ config(materialized='view') }}

SELECT
    TRIM(Invoice) AS invoice_id,
    TRIM(StockCode) AS product_id,
    TRIM(Description) AS product_description,
    Quantity AS quantity,
    InvoiceDate AS invoice_date,
    CAST(Price AS NUMERIC) AS unit_price,
    CAST(CustomerID AS INT64) AS customer_id,
    TRIM(Country) AS country,
    Quantity * CAST(Price AS NUMERIC) AS total_amount

FROM {{ source('retail_raw', 'raw_retail_sales') }}