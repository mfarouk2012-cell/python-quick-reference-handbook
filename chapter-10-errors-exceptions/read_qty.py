from quantity import QuantityError, check

def read_qty(text):
    try:
        number = int(text)
    except ValueError as cause:
        raise QuantityError("Invalid qty") from cause
    return check(number)

try:
    read_qty("four")
except QuantityError as error:
    print(error)
    print(type(error.__cause__).__name__)
