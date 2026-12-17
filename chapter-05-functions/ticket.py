def ticket(code, /, qty=1, *, rush):
    return code, qty, rush

print(ticket("A", rush=False))
print(ticket("B", 2, rush=True))
