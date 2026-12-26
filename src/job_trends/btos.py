import gzip

import pandas as pd

from job_trends.config import RAW_DIR


def read_sheet(file_name, sheet_name):
    latest_file = sorted(RAW_DIR.glob(f"*/{file_name}.gz"))[-1]
    with gzip.open(latest_file) as file:
        sheet = pd.read_excel(file, sheet_name=sheet_name)
    sheet.columns = [str(name).strip() for name in sheet.columns]
    return sheet


def read_responses(file_name, sheet_name):
    estimates_sheet = read_sheet(file_name, sheet_name)
    responses = estimates_sheet.melt(
        id_vars=["Sector", "Question ID", "Question", "Answer ID", "Answer"],
        var_name="period",
        value_name="estimate",
    )
    responses["estimate"] = pd.to_numeric(
        responses["estimate"].astype(str).str.rstrip("%"), errors="coerce"
    )
    responses = responses.dropna(subset=["Question ID", "estimate"])
    responses = responses.rename(
        columns={
            "Sector": "naics_sector",
            "Question ID": "question_id",
            "Question": "question",
            "Answer ID": "answer_id",
            "Answer": "answer",
        }
    )
    responses["naics_sector"] = responses["naics_sector"].astype(str).str.removesuffix(".0")
    return responses.astype({"period": int, "question_id": int})


def read_period_dates(file_name, columns):
    period_dates = read_sheet(file_name, "Collection and Reference Dates")
    period_dates["Smpdt"] = pd.to_numeric(period_dates["Smpdt"], errors="coerce")
    period_dates = period_dates.dropna(subset=["Smpdt"])
    period_dates = period_dates.rename(columns={"Smpdt": "period", **columns})
    period_dates = period_dates[["period", *columns.values()]]
    period_dates["period"] = period_dates["period"].astype(int)
    for column in columns.values():
        period_dates[column] = pd.to_datetime(period_dates[column])
    return period_dates