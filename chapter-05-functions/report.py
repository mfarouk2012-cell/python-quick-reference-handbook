def price(qty, *, rate):
    return qty * rate

def report(*args, **kwargs):
    cost = price(*args, **kwargs)
    return f"Total {cost}"

print(report(3, rate=4))
