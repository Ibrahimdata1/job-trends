from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RAW_DIR = ROOT / "data" / "raw"
REPORTS_DIR = ROOT / "reports"
HIRING_LAB_URL = "https://raw.githubusercontent.com/hiring-lab"
BTOS_URL = "https://www.census.gov/hfp/btos/downloads"
USER_AGENT = "job-trends/0.1 (+https://github.com/Ibrahimdata1/job-trends)"

SECTOR_FILE = "job_postings_by_sector_US.csv"
AI_FILE = "AI_posting.csv"
BTOS_SECTOR_FILE = "btos_sector.xlsx"
BTOS_AI_OLD_FILE = "btos_ai_old_wording.xlsx"
DATABASE_PATH = ROOT / "data" / "job_trends.duckdb"

SOURCES = {
    SECTOR_FILE: f"{HIRING_LAB_URL}/job_postings_tracker/master/US/{SECTOR_FILE}",
    AI_FILE: f"{HIRING_LAB_URL}/ai-tracker/main/{AI_FILE}",
    BTOS_SECTOR_FILE: f"{BTOS_URL}/Sector.xlsx",
    BTOS_AI_OLD_FILE: f"{BTOS_URL}/AI%20Core%20Questions.xlsx",
}

EXPECTED_START = {".csv": b"date,", ".xlsx": b"PK"}