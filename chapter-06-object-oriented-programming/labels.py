class Label:
    size = "M"
    def text(self):
        return "Size " + self.size

class Small(Label):
    size = "S"

class Large(Label):
    size = "L"

print(Small().text(), Large().text())
