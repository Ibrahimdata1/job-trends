with raw as (
    select *
    from read_csv('data/raw/*/AI_posting.csv.gz', filename = true)
)

select
    date as posting_date,
    jobcountry as country,
    AI_share_postings as ai_share
from raw
where filename = (select max(filename) from raw)