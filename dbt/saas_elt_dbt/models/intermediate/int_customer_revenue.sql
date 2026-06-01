{{ config(materialized='table', schema='INTERMEDIATE') }}

select
    customer_id,

    count(payment_id) as total_payments,

    sum(amount) as lifetime_value,

    avg(amount) as avg_payment_amount,

    min(payment_date) as first_payment_date,

    max(payment_date) as latest_payment_date

from {{ ref('stg_payments') }}

where payment_status = 'successful'

group by customer_id