catalog = {"pen": 4}

def price(code):
    try:
        return catalog[code]
    except KeyError:
        print("Missing code", code)
        raise

try:
    print(price("pad"))
except KeyError:
    print("Choose another code")
