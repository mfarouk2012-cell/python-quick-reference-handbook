def show(n):
    print(n)

def split(n):
    return n // 3, n % 3

print(show(7))
boxes, loose = split(7)
print(boxes, loose)
