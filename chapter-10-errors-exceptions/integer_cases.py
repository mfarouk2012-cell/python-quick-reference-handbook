for value in ("4", "four", None):
    try:
        number = int(value)
    except (TypeError, ValueError) as err:
        print(type(err).__name__)
    else:
        print(number)
