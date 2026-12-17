values = [4, 7, 9]
target = 7
for value in values:
    if value == target:
        print("Found", value)
        break
else:
    print("Missing", target)
