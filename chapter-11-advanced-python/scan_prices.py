scans = [("A", 4), ("B", 7), ("A", 5)]

codes = [k for k, v in scans]
unique = {k for k, v in scans}
latest = {k: v for k, v in scans}

print(codes)
print(sorted(unique))
print(latest)
