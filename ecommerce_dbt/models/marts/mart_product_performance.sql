SELECT 
    p.product_id,
    p.product_name,
    p.category,
    p.brand,
    COUNT(oi.order_item_id) AS total_units_sold,
    SUM(oi.sale_price) AS total_revenue,
    SUM(oi.sale_price - p.cost) AS total_profit
FROM {{ ref('stg_order_items') }} oi
JOIN {{ ref('stg_products') }} p ON oi.product_id = p.product_id
WHERE oi.item_status NOT IN ('Cancelled', 'Returned')
GROUP BY 
    p.product_id,
    p.product_name,
    p.category,
    p.brand
