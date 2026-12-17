from pathlib import Path
from tempfile import TemporaryDirectory
from shutil import copyfile, move

with TemporaryDirectory() as folder:
    root = Path(folder)
    box = root / "box"
    box.mkdir()
    src = root / "note.txt"
    src.write_text("tea", encoding="utf-8")
    draft = root / "draft.txt"
    copyfile(src, draft)
    dest = box / "final.txt"
    move(draft, dest)
    print(draft.exists(), dest.exists())
    dest.unlink()
    print(src.exists(), dest.exists())
