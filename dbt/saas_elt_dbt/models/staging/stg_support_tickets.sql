{{ config(materialized='view', schema='STAGING') }}

select
    ticket_id,
    customer_id,
    created_at,
    issue_category,
    priority,
    resolution_status
from {{ source('raw', 'SUPPORT_TICKETS') }}