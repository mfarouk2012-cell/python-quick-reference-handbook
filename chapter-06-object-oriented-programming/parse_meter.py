class Meter:
    def __init__(self, value):
        self.value = value
    @classmethod
    def parse(cls, text):
        return cls(int(text))
    @staticmethod
    def valid(n):
        return n >= 0

m = Meter.parse("8")
print(m.value, Meter.valid(m.value))
