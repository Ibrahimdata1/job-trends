import gzip
from datetime import date
from urllib.request import urlopen

from job_trends.config import RAW_DIR, SECTOR_FILE, SECTOR_URL


def main():
    folder = RAW_DIR / date.today().isoformat()
    target = folder / f"{SECTOR_FILE}.gz"

    if target.exists():
        print("already have:", target)
        return

    with urlopen(SECTOR_URL, timeout=60) as response:
        content = response.read()
    if not content.startswith(b"date,"):
        raise ValueError("downloaded file does not look like the expected CSV")

    folder.mkdir(parents=True, exist_ok=True)
    target.write_bytes(gzip.compress(content))
    print("saved:", target, len(content), "bytes ->", target.stat().st_size, "bytes")


if __name__ == "__main__":
    main()