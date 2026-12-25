import gzip
from datetime import date
from urllib.request import Request, urlopen
from pathlib import Path
from job_trends.config import EXPECTED_START, RAW_DIR, SOURCES, USER_AGENT

def download(file_name, url):
    folder = RAW_DIR / date.today().isoformat()
    target = folder / f"{file_name}.gz"

    if target.exists():
        print("already have:", target)
        return

    request = Request(url, headers={"User-Agent": USER_AGENT})
    with urlopen(request, timeout=60) as response:
        content = response.read()
    file_type = Path(file_name).suffix
    if not content.startswith(EXPECTED_START[file_type]):
        raise ValueError(f"{file_name} does not look like a {file_type} file")
    folder.mkdir(parents=True, exist_ok=True)
    target.write_bytes(gzip.compress(content))
    print("saved:", target, len(content), "bytes ->", target.stat().st_size, "bytes")


def main():
    for file_name, url in SOURCES.items():
        download(file_name, url)


if __name__ == "__main__":
    main()