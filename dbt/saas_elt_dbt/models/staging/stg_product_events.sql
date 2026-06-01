{{ config(materialized='view', schema='STAGING') }}

select
    raw_data:event_id::string as event_id,
    raw_data:customer_id::string as customer_id,
    raw_data:event_type::string as event_type,
    raw_data:event_timestamp::timestamp as event_timestamp,
    raw_data:device_type::string as device_type,
    raw_data:session_id::string as session_id,
    raw_data:event_data.feature_name::string as feature_name,
    raw_data:event_data.duration_seconds::integer as duration_seconds

from {{ source('raw', 'PRODUCT_EVENTS') }}