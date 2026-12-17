from datetime import date, timedelta
from pathlib import Path
import re

p = Path("reports/2024-02-28.csv")
fmt = r"[0-9]{4}-[0-9]{2}-[0-9]{2}"
if p.suffix == ".csv" and re.fullmatch(fmt, p.stem):
    day = date.fromisoformat(p.stem)
    print(day + timedelta(days=1))
