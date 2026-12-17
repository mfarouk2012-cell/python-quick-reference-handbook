for row in ({}, {"qty": "two"}, {"qty": "0"}):
    try:
        n = int(row["qty"])
    except KeyError:
        print("Missing")
    except ValueError:
        print("Bad text")
    else:
        print(n)
