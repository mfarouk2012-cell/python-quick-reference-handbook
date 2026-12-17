seats = {(3, 4): "window"}
group = frozenset(["A", "B"])
teams = {group: 2}
print(seats[(3, 4)])
print(teams[frozenset(["B", "A"])])
