class Meter:
    def __init__(self, value):
        self.value = value

a = Meter(3)
b = Meter(8)
print(a.value, b.value)
print(a is b)
