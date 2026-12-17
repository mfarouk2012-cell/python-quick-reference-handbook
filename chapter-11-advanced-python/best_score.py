def best(scores: list[int]) -> str | None:
    if not scores:
        return None
    return f"Best {max(scores)}"

for scores in ([2, 8], [], [0]):
    label = best(scores)
    if label is None:
        print("No scores")
    else:
        print(label)
