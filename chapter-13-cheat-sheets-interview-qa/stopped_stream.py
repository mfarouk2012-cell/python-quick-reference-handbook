from io import StringIO

try:
    with StringIO("3\nbad\n5\n") as f:
        values = (int(line) for line in f)
        print(next(values))
        print(next(values))
except ValueError:
    print("Bad line")
    print(f.closed, next(values, "Done"))
