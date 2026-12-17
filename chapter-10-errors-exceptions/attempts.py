for text in ("4", "x"):
    try:
        qty = int(text)
    except ValueError:
        print("Enter a number")
    else:
        print("Quantity", qty)
    finally:
        print("Attempt complete")
