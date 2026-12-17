def shipping(weight, rate=3):
    return weight * rate

print(shipping(weight=2))
print(shipping(2, 5))
print(shipping(rate=5, weight=2))
