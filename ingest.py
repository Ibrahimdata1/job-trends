import gzip
from datetime import date
from pathlib import Path
from urllib.request import urlopen
from config import ROOT

URL = "https://raw.githubusercontent.com/hiring-lab/job_postings_tracker/master/US/job_postings_by_sector_US.csv"

folder = ROOT / "data/raw" / date.today().isoformat()
target = folder / "job_postings_by_sector_US.csv.gz"

if target.exists():
    print("already have:", target)
else:
    with urlopen(URL, timeout=60) as response:
        content = response.read()
    if not content.startswith(b"date,"):
        raise ValueError("downloaded file does not look like the expected CSV")
    folder.mkdir(parents=True, exist_ok=True)
    target.write_bytes(gzip.compress(content))
    print("saved:", target, len(content), "bytes ->", target.stat().st_size, "bytes")