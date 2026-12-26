select naics_sector, period, question_id, answer_id, count(*) as row_count
from {{ ref('stg_btos_sector') }}
group by all
having count(*) > 1