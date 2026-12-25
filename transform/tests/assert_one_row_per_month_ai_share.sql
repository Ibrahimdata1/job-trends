select
    month,
    count(*) as row_count
from {{ ref('monthly_ai_share') }}
group by all
having count(*) > 1