def total(units):
    if type(units) is not int or units < 0:
        raise ValueError("Invalid count")
    return 4 * units

if __name__ == "__main__":
    assert total(3) == 12
    print(total(0))
    try:
        total(-1)
    except ValueError as err:
        print(err)
