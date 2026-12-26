from job_trends.btos import read_period_dates, read_responses
from job_trends.config import BTOS_SECTOR_FILE


def model(dbt, session):
    dbt.config(materialized="table")

    responses = read_responses(BTOS_SECTOR_FILE, "Response Estimates")
    period_dates = read_period_dates(
        BTOS_SECTOR_FILE,
        {"Ref End": "reference_end", "Publication Date": "publication_date"},
    )
    return responses.merge(period_dates, on="period", validate="many_to_one")