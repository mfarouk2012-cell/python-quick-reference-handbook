class Timer:
    def __init__(self, minutes):
        self.minutes = minutes
    def __str__(self):
        return f"{self.minutes} min"
    def __repr__(self):
        return f"Timer({self.minutes})"

t = Timer(7)
print(t)
print(repr(t))
