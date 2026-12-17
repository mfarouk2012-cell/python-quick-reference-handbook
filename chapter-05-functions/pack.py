def pack(item, bag=None):
    if bag is None:
        bag = []
    bag.append(item)
    return bag

print(pack("A"))
print(pack("B"))
