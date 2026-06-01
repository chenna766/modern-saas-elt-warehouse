{{ config(materialized='table', schema='MARTS') }}

select

    c.customer_id,
    c.first_name,
    c.last_name,
    c.email,
    c.country,
    c.signup_date,
    c.acquisition_channel,
    c.account_status

from {{ ref('stg_customers') }} c