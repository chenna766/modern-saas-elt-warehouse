{{ config(materialized='view', schema='STAGING') }}

select
    payment_id,
    customer_id,
    subscription_id,
    payment_date,
    amount,
    payment_status,
    payment_method
from {{ source('raw', 'PAYMENTS') }}