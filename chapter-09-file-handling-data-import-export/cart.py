import csv

rows = [["item", "qty"], ["Tea, mint", 2]]
with open("cart.csv", "x", newline="",
          encoding="utf-8") as f:
    csv.writer(f).writerows(rows)

with open("cart.csv", newline="",
          encoding="utf-8") as f:
    reader = csv.reader(f)
    print(next(reader))
    for row in reader:
        print(row, int(row[1]) * 3)
