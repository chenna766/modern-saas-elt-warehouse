{{ config(materialized='view', schema='STAGING') }}

select
    plan_id,
    plan_name,
    monthly_price,
    billing_cycle,
    max_users
from {{ source('raw', 'SUBSCRIPTION_PLANS') }}