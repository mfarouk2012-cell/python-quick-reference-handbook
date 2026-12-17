a = [["A"]]
b = a.copy()
b[0].append("B")
b.append(["C"])
print(a)
print(b)
print(a is b, a[0] is b[0])
