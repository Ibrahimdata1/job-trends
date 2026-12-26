{{ config(materialized='table') }}

select
    date_trunc('month', posting_date)::date as month,
    avg(ai_share) as ai_share
from {{ ref('stg_ai_postings') }}
where country = 'US'
group by all
having count(*) = day(last_day(month))