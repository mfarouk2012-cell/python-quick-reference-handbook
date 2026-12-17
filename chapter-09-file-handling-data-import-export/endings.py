raw = "café\r\n".encode("utf-8")
with open("word.txt", "xb") as f:
    f.write(raw)
with open("word.txt", "rb") as f:
    print(f.read().hex(" "))
with open("word.txt", encoding="utf-8") as f:
    print(repr(f.read()))
print(f.closed)
