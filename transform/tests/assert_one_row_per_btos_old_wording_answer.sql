select naics_sector, period, question_id, answer_id, count(*) as row_count
from {{ ref('stg_btos_ai_old_wording') }}
group by all
having count(*) > 1