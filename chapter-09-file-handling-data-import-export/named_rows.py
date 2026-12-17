import csv

rows = [{"item": "a,b", "qty": "2"},
        {"item": "pen", "qty": "4"}]
with open("items.csv", "x", newline="",
          encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["item", "qty"])
    w.writeheader()
    w.writerows(rows)

with open("items.csv", newline="",
          encoding="utf-8") as f:
    saved = list(csv.DictReader(f))
print(saved[0]["item"])
print(saved == rows)
