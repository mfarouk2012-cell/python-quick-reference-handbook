class Ticket:
    def __init__(self, price):
        self.price = price

    def bill(self, qty, /, *, fee=0):
        return self.price * qty + fee

t = Ticket(5)
print(t.bill(2, fee=1))
print(Ticket.bill(t, 2))
