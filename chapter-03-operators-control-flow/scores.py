labels = ["A", "B", "C"]
scores = [8, 5]
pairs = zip(labels, scores)
for rank, pair in enumerate(pairs, start=1):
    label, score = pair
    print(rank, label, score)
