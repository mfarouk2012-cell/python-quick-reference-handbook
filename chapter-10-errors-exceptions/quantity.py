class QuantityError(ValueError):
    pass

def check(qty):
    if type(qty) is not int:
        raise TypeError("Expected an integer")
    if not 1 <= qty <= 999:
        raise QuantityError("Use 1 to 999")
    return qty

if __name__ == "__main__":
    for qty in (4, 0):
        try:
            print(check(qty))
        except QuantityError as error:
            print(error)
