rows = [("A", 8), ("B", 3)]
ranked = sorted(rows, key=lambda row: row[1])
print(ranked)
print(callable(len), callable(8))
