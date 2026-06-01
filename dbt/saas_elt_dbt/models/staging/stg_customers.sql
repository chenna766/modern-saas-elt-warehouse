{{ config(materialized='view', schema='STAGING') }}

select
    customer_id,
    lower(trim(first_name)) as first_name,
    lower(trim(last_name)) as last_name,
    lower(trim(email)) as email,
    country,
    signup_date,
    acquisition_channel,
    account_status
from {{ source('raw', 'CUSTOMERS') }}