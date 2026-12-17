import json

order = {"shop": "Café", "counts": [2, 4]}
with open("order.json", "x", encoding="utf-8") as f:
    json.dump(order, f, ensure_ascii=False,
              indent=2, allow_nan=False)

with open("order.json", encoding="utf-8") as f:
    saved = json.load(f)
print(saved["shop"])
print(saved == order)
