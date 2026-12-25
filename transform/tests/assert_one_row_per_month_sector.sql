select
    month,
    sector,
    count(*) as row_count
from {{ ref('monthly_job_postings') }}
group by all
having count(*) > 1