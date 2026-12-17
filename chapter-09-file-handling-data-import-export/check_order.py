def parse(row):
    if len(row) != 2:
        return None
    item, qty = (s.strip() for s in row)
    if not item or not 1 <= len(qty) <= 3:
        return None
    if not (qty.isascii() and qty.isdecimal()):
        return None
    if int(qty) == 0:
        return None
    return {"item": item, "qty": int(qty)}

if __name__ == "__main__":
    print(parse(["pen", "4"]))
    print(parse(["pad", ""]))
