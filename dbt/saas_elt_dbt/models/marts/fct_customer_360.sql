{{ config(materialized='table', schema='MARTS') }}

select

    c.customer_id,
    c.email,
    c.country,
    c.account_status,

    r.total_payments,
    r.lifetime_value,
    r.avg_payment_amount,

    a.total_events,
    a.avg_session_duration,

    r.first_payment_date,
    r.latest_payment_date,

    a.first_activity,
    a.latest_activity

from {{ ref('stg_customers') }} c

left join {{ ref('int_customer_revenue') }} r
    on c.customer_id = r.customer_id

left join {{ ref('int_customer_activity') }} a
    on c.customer_id = a.customer_id