from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
from job_trends.config import RAW_DIR, REPORTS_DIR, SECTOR_FILE

latest = sorted(RAW_DIR.glob(f"*/{SECTOR_FILE}.gz"))[-1]
df = pd.read_csv(latest, parse_dates=["date"])

total = df[df["variable"] == "total postings"]
by_sector = total.pivot(index="date", columns="display_name", values="indeed_job_postings_index")
print(latest, by_sector.shape, "missing:", by_sector.isna().sum().sum())

axes = by_sector.plot(subplots=True, layout=(10, 5), figsize=(20, 24), sharex=True, sharey=True, legend=False)
for ax, name in zip(axes.flat, by_sector.columns):
    ax.set_title(name, fontsize=10)
    ax.axhline(100, color="gray", linewidth=0.8)
for ax in axes.flat[len(by_sector.columns):]:
    ax.set_visible(False)

REPORTS_DIR.mkdir(exist_ok=True)
plt.tight_layout()
plt.savefig(REPORTS_DIR / "all_sectors.png", dpi=100)