with open("qty.txt", "xb") as f:
    f.write(b"2\n4\n6\n")
total = 0
with open("qty.txt", encoding="utf-8") as f:
    for line in f:
        total += int(line)
print(total)

with open("qty.txt", "rb") as f:
    size = 0
    while block := f.read(4):
        size += len(block)
    print(size)
