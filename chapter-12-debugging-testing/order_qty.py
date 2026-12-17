import json

def read_qty(text):
    row = json.loads(text)
    if not isinstance(row, dict):
        raise ValueError("Expected object")
    qty = row.get("qty")
    if type(qty) is not int or not 1 <= qty <= 99:
        raise ValueError("Invalid quantity")
    return qty

print(read_qty('{"qty": 3}'))
