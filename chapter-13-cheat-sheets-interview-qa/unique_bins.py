a = [3, 1]
seen = set(a)
seen.update([3, 2])
print(sorted(seen))
print(a)
