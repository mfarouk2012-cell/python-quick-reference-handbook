nums = [1, 2, 3, 4]
evens = filter(lambda n: n % 2 == 0, nums)
doubled = map(lambda n: n * 2, evens)
print(list(doubled))
print(list(doubled))
