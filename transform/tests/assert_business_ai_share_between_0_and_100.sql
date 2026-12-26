select *
from {{ ref('monthly_business_ai_use') }}
where current_use_share not between 0 and 100
   or current_unsure_share not between 0 and 100
   or expected_use_share not between 0 and 100
   or expected_unsure_share not between 0 and 100