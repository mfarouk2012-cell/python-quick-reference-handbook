rows = ["XX", "X.", ".."]
for r, row in enumerate(rows, 1):
    for s, seat in enumerate(row, 1):
        if seat == ".":
            print(r, s)
            break
    else:
        print(r, "full")
