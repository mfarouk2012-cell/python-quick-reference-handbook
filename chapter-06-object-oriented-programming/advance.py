class Meter:
    def __init__(self, value):
        self.value = value

    def add(self, step):
        self.value += step

m = Meter(3)
result = m.add(2)
print(m.value, result)
