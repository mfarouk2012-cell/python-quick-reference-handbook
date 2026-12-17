from pathlib import Path

p = Path("data") / "notes.txt"
print(p.is_absolute())
print(p.name, p.suffix)
print(p.exists())
