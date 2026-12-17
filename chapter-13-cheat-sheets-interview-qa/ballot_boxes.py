from collections import Counter as Tally

class Ballot:
    def __init__(self):
        self.votes = Tally()

a, b = Ballot(), Ballot()
a.votes["yes"] += 1
print(a.votes["yes"], b.votes["yes"])
print("yes" in b.votes)
