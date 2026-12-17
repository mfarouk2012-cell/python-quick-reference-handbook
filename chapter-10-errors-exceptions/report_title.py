from pathlib import Path
from tempfile import TemporaryDirectory

def title(path):
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return "Orders"
    return text.strip()

with TemporaryDirectory() as folder:
    p = Path(folder) / "title.txt"
    print(title(p))
    p.write_text("Daily orders", encoding="utf-8")
    print(title(p))
