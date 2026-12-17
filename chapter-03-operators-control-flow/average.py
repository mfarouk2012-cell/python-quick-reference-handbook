total = 18
for count in (0, 3, 6):
    high = count != 0 and total / count > 5
    print(count, high)
