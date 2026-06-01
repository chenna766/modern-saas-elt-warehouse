{{ config(materialized='table', schema='INTERMEDIATE') }}

select
    customer_id,

    count(event_id) as total_events,

    count(distinct session_id) as total_sessions,

    avg(duration_seconds) as avg_session_duration,

    min(event_timestamp) as first_activity,

    max(event_timestamp) as latest_activity

from {{ ref('stg_product_events') }}

group by customer_id