WITH session_events AS (
    SELECT 
        session_id,
        user_id,
        COUNT(CASE WHEN event_type = 'home' THEN 1 END) AS is_visited,
        COUNT(CASE WHEN event_type = 'product' THEN 1 END) AS is_viewed_product,
        COUNT(CASE WHEN event_type = 'cart' THEN 1 END) AS is_added_to_cart,
        COUNT(CASE WHEN event_type = 'purchase' THEN 1 END) AS is_purchased
    FROM {{ ref('stg_events') }}
    GROUP BY session_id, user_id
)
SELECT
    COUNT(DISTINCT session_id) AS total_sessions,
    COUNT(DISTINCT CASE WHEN is_visited > 0 THEN session_id END) AS visited_sessions,
    COUNT(DISTINCT CASE WHEN is_viewed_product > 0 THEN session_id END) AS viewed_product_sessions,
    COUNT(DISTINCT CASE WHEN is_added_to_cart > 0 THEN session_id END) AS cart_sessions,
    COUNT(DISTINCT CASE WHEN is_purchased > 0 THEN session_id END) AS purchased_sessions
FROM session_events
