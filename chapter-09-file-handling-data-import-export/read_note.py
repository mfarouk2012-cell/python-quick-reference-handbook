from pathlib import Path
from tempfile import TemporaryDirectory

def show(path):
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        print("Check the path")
    except PermissionError:
        print("Access denied")
    else:
        print(text)

with TemporaryDirectory() as folder:
    show(Path(folder) / "missing.txt")
