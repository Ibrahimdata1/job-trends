{{ config(materialized='table') }}

with old_wording as (
    select
        'old' as wording,
        naics_sector,
        publication_date,
        answer,
        estimate,
        case question_id when 7 then 'current' when 24 then 'expected' end as use_timing
    from {{ ref('stg_btos_ai_old_wording') }}
    where question_id in (7, 24) and answer in ('Yes', 'Do not know')
),

new_wording as (
    select
        'new' as wording,
        naics_sector,
        publication_date,
        answer,
        estimate,
        case question_id when 7 then 'current' when 28 then 'expected' end as use_timing
    from {{ ref('stg_btos_sector') }}
    where question_id in (7, 28) and answer in ('Yes', 'Do not know')
),

both_wordings as (
    select * from old_wording
    union all
    select * from new_wording
),

dated as (
    select *, greatest(publication_date::date, date '2023-10-26') as available_date
    from both_wordings
)

select
    date_trunc('month', available_date)::date as month,
    naics_sector,
    wording,
    avg(estimate) filter (where use_timing = 'current' and answer = 'Yes') as current_use_share,
    avg(estimate) filter (where use_timing = 'current' and answer = 'Do not know') as current_unsure_share,
    avg(estimate) filter (where use_timing = 'expected' and answer = 'Yes') as expected_use_share,
    avg(estimate) filter (where use_timing = 'expected' and answer = 'Do not know') as expected_unsure_share
from dated
where date_trunc('month', available_date) < (select date_trunc('month', max(available_date)) from dated)
group by all