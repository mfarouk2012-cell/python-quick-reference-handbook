values = [2, 5]
a = iter(values)
b = iter(values)
print(next(a))
print(next(a))

try:
    next(a)
except StopIteration:
    print("End")

print(next(b))
print(iter(a) is a)
