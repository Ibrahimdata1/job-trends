from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RAW_DIR = ROOT / "data" / "raw"
REPORTS_DIR = ROOT / "reports"
SECTOR_FILE = "job_postings_by_sector_US.csv"
SECTOR_URL = f"https://raw.githubusercontent.com/hiring-lab/job_postings_tracker/master/US/{SECTOR_FILE}"