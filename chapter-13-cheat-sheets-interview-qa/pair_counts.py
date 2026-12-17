a = [4, 0, 7]
for tag, n in zip("ABC", a, strict=True):
    if n:
        print(tag, n)
