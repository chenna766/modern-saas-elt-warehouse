{{ config(materialized='view', schema='STAGING') }}

select
    subscription_id,
    customer_id,
    plan_id,
    subscription_start,
    subscription_end,
    subscription_status,
    auto_renew
from {{ source('raw', 'SUBSCRIPTIONS') }}