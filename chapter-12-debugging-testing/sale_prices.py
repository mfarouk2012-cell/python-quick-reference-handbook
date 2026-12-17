a, b = 1200, 850
before = [a - a // 10, b - b // 10]

def sale(cents):
    discount = cents // 10
    return cents - discount

after = [sale(a), sale(b)]
print(after)
print(before == after)
assert sale(19) == 18
