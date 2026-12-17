import csv
import json
from check_order import parse
orders = []
with open("orders.csv", newline="",
          encoding="utf-8") as f:
    reader = csv.reader(f)
    if next(reader, None) != ["item", "qty"]:
        raise ValueError("Check the header")
    for number, row in enumerate(reader, 1):
        order = parse(row)
        if order is None:
            print("Rejected", number)
        else:
            orders.append(order)
with open("orders.json", "x", encoding="utf-8") as f:
    json.dump(orders, f, indent=2)
print("Saved", len(orders))
