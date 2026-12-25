with raw as (
    select *
    from read_csv('data/raw/*/job_postings_by_sector_US.csv.gz', quote = '"', filename = true)
)

select
    date as posting_date,
    display_name as sector,
    indeed_job_postings_index as postings_index
from raw
where variable = 'total postings'
  and filename = (select max(filename) from raw)