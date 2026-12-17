items = 7
capacity = 4
full, left = divmod(items, capacity)
needed = full + (1 if left else 0)

print("Full boxes", full)
print("Boxes needed", needed)
