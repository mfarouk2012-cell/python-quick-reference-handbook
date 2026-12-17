with open("days.txt", "x", encoding="utf-8") as f:
    f.write("Day\nMon\nTue\n")
with open("days.txt", "a", encoding="utf-8") as f:
    f.write("Wed\n")
with open("days.txt", encoding="utf-8") as f:
    print(f.readline().rstrip("\n"))
    print(f.read().splitlines())
    print(repr(f.readline()))
