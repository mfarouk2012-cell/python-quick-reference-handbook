class Label:
    def text(self):
        return "Item"

class Sale(Label):
    def text(self):
        return super().text() + "!"

print(Label().text())
print(Sale().text())
