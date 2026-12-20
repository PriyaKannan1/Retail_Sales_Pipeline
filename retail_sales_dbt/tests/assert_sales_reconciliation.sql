WITH fact_sales AS (

    SELECT
        COUNT(*) AS total_transaction_lines,
        SUM(quantity) AS total_units_sold,
        SUM(total_amount) AS total_sales
    FROM {{ ref('fct_retail_sales') }}
    WHERE transaction_type = 'SALE'

),

aggregated_sales AS (

    SELECT
        'Daily Aggregation' AS data_layer,
        SUM(total_transaction_lines) AS total_transaction_lines,
        SUM(total_units_sold) AS total_units_sold,
        SUM(total_sales) AS total_sales
    FROM {{ ref('agg_daily_sales') }}

    UNION ALL

    SELECT
        'Country Aggregation',
        SUM(total_transaction_lines),
        SUM(total_units_sold),
        SUM(total_sales)
    FROM {{ ref('agg_country_sales') }}

    UNION ALL

    SELECT
        'Product Aggregation',
        SUM(total_transaction_lines),
        SUM(total_units_sold),
        SUM(total_sales)
    FROM {{ ref('agg_product_sales') }}

)

SELECT
    a.*
FROM aggregated_sales a
CROSS JOIN fact_sales f
WHERE a.total_transaction_lines IS DISTINCT FROM
      f.total_transaction_lines
   OR a.total_units_sold IS DISTINCT FROM
      f.total_units_sold
   OR a.total_sales IS DISTINCT FROM
      f.total_sales