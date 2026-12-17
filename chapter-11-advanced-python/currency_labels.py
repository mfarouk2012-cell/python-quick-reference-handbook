def make_label(currency):
    def label(amount):
        return f"{amount} {currency}"
    return label

euro = make_label("EUR")
dollar = make_label("USD")
print(euro(8))
print(dollar(8))
print(euro(12))
