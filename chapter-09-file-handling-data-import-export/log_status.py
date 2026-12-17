with open("log.txt", "x", encoding="utf-8") as f:
    f.write("packed\n")
with open("log.txt", "a", encoding="utf-8") as f:
    f.write("sent\n")
with open("log.txt", encoding="utf-8") as f:
    print(f.read(), end="")
