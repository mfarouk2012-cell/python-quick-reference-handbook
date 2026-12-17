from pathlib import Path

p = Path("status.txt")
status = "packed"
with p.open("x", encoding="utf-8") as f:
    f.write(status)
status = "sent"
print(status)
print(p.read_text(encoding="utf-8"))
