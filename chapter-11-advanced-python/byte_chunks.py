from io import BytesIO

with BytesIO(b"ABCDE") as source:
    chunks = iter(lambda: source.read(2), b"")
    print(source.tell())
    print(next(chunks))
    print(list(chunks))
    print(next(chunks, "Done"))
