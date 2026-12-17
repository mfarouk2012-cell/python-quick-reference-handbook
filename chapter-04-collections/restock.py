stock = {"pen": 4}
print(stock.get("pad", 0), len(stock))
print(stock.setdefault("pad", 0), len(stock))
stock.update(pen=6)
print(stock)
