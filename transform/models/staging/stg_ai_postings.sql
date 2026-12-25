with raw as (
    select *
    from read_csv('data/raw/*/AI_posting.csv.gz', filename = true)
)

select
    date as posting_date,
    AI_share_postings as ai_share
from raw
where jobcountry = 'US'
  and filename = (select max(filename) from raw)