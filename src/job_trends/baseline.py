import duckdb
import pandas as pd

from job_trends.config import DATABASE_PATH

HORIZON_MONTHS = 6
FLAT_LIMIT_PCT = 10


def load_monthly_postings():
    with duckdb.connect(str(DATABASE_PATH), read_only=True) as connection:
        return connection.sql("select * from monthly_job_postings").df()


def add_actual_change(postings):
    future = postings.rename(columns={"postings_index": "future_index"})
    future["month"] = future["month"] - pd.DateOffset(months=HORIZON_MONTHS)
    examples = postings.merge(future, on=["month", "sector"], validate="one_to_one")
    ratio = examples["future_index"] / examples["postings_index"]
    examples["actual_change_pct"] = (ratio - 1) * 100
    return examples


def score_baseline(examples):
    predicted_change_pct = 0
    error = (examples["actual_change_pct"] - predicted_change_pct).abs()
    scored = examples.assign(error=error, is_flat=error <= FLAT_LIMIT_PCT)
    return scored.groupby(scored["month"].dt.year).agg(
        mae=("error", "mean"),
        flat_correct_share=("is_flat", "mean"),
        row_count=("error", "size"),
    )


def main():
    examples = add_actual_change(load_monthly_postings())
    print("All sectors, by forecast start year")
    print(score_baseline(examples).round(2))
    print("\nData & Analytics")
    print(score_baseline(examples[examples["sector"] == "Data & Analytics"]).round(2))


if __name__ == "__main__":
    main()