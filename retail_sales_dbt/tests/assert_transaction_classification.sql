SELECT
    invoice_id,
    quantity,
    unit_price,
    transaction_type

FROM {{ ref('fct_retail_sales') }}

WHERE transaction_type IS DISTINCT FROM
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
    END