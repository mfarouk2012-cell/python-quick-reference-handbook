sizes = [2, 3, 4]
areas = (n * n for n in sizes)

print(next(areas))
print(sum(areas))
print(sum(areas))
print(sum(n * n for n in sizes))
