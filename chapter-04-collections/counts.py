from collections import Counter, defaultdict
counts = Counter("aba")
totals = defaultdict(int)
for key in "aba":
    totals[key] += 1
print(counts["a"], counts["z"])
print(dict(totals))
