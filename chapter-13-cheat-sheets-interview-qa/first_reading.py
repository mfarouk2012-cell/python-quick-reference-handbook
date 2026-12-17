value = 9

def choose(items):
    for value in items:
        if value is not None:
            break
    else:
        return "missing"
    return value

print(choose([None, 0, 5]), value)
print(choose([]))
