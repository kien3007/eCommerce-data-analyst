SELECT 
    id AS product_id,
    category,
    name AS product_name,
    brand,
    cost,
    retail_price
FROM {{ source('thelook', 'products') }}
