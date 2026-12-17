class Step:
    def __enter__(self):
        print("Enter")
        return self

    def __exit__(self, kind, error, trace):
        print("Exit")
        return False

try:
    with Step():
        pass
    with Step():
        raise ValueError("Bad row")
except ValueError as err:
    print(err)
