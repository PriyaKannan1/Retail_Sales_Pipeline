SELECT
    invoice_id,
    quantity,
    unit_price,
    total_amount

FROM {{ ref('stg_retail_sales') }}

WHERE total_amount IS DISTINCT FROM
      (quantity * unit_price)