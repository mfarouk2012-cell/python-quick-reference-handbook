import sys
if len(sys.argv) != 3:
    raise SystemExit("Usage: total.py QTY PRICE")
try:
    qty = int(sys.argv[1])
    price = int(sys.argv[2])
except ValueError:
    raise SystemExit("Enter whole numbers.")
print("Total:", qty * price)
