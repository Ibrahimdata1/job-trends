from job_trends.btos import read_period_dates, read_responses
from job_trends.config import BTOS_AI_OLD_FILE, BTOS_SECTOR_FILE


def model(dbt, session):
    dbt.config(materialized="table")

    responses = read_responses(BTOS_AI_OLD_FILE, "Sector Estimates")
    reference_dates = read_period_dates(BTOS_AI_OLD_FILE, {"Ref End": "reference_end"})
    publication_dates = read_period_dates(
        BTOS_SECTOR_FILE, {"Publication Date": "publication_date"}
    )
    return responses.merge(reference_dates, on="period", validate="many_to_one").merge(
        publication_dates, on="period", validate="many_to_one"
    )