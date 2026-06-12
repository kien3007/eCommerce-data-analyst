SELECT 
    id AS user_id,
    first_name,
    last_name,
    email,
    age,
    gender,
    state,
    city,
    country,
    traffic_source,
    created_at
FROM {{ source('thelook', 'users') }}
