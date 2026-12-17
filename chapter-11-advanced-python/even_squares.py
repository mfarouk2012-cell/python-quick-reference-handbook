squares = [n * n for n in range(6) if n % 2 == 0]
print(squares)

loop = []
for n in range(6):
    if n % 2 == 0:
        loop.append(n * n)
print(loop == squares)
