{{ config(materialized='table') }}

select
    date_trunc('month', posting_date)::date as month,
    sector,
    avg(postings_index) as postings_index
from {{ ref('stg_job_postings') }}
group by all
having count(*) = day(last_day(month))