class Ticket:
    def __init__(self, seat):
        self.seat = seat
    def __eq__(self, other):
        if type(other) is not type(self):
            return NotImplemented
        return self.seat == other.seat

a = Ticket(7)
b = Ticket(7)
print(a == b, a is b)
