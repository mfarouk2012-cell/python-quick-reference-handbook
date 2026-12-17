class Bag:
    def __init__(self):
        self.items = []

a = Bag()
b = Bag()
a.items.append("A")
print(a.items, b.items)
print(a.items is b.items)
