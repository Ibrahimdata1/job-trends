import pandas as pd

url = "https://raw.githubusercontent.com/hiring-lab/job_postings_tracker/master/US/job_postings_by_sector_US.csv"
df = pd.read_csv(url, parse_dates=["date"])

is_data = df["display_name"] == "Data & Analytics"
is_total = df["variable"] == "total postings"
data = df[is_data & is_total]

daily = data.set_index("date")["indeed_job_postings_index"]
monthly = daily.resample("MS").agg(["mean", "count"])
print(monthly.tail(12).round(1))