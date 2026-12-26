select month, naics_sector, wording, count(*) as row_count
from {{ ref('monthly_business_ai_use') }}
group by all
having count(*) > 1