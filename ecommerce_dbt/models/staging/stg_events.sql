SELECT 
    id AS event_id,
    user_id,
    session_id,
    event_type,
    uri,
    created_at AS event_created_at
FROM {{ source('thelook', 'events') }}
