count = 3
expected = [1, 2, 3]
actual = list(range(1, count))
print(actual, actual == expected)

fixed = list(range(1, count + 1))
print(fixed, fixed == expected)
