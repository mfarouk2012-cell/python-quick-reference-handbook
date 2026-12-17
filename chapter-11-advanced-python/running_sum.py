def balances(amounts):
    total = 0
    for amount in amounts:
        total += amount
        yield total

steps = balances([3, 5, 2])
print(next(steps))
print(list(steps))
print(list(steps))
