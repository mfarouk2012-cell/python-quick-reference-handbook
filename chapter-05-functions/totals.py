def sum_all(*args, **kwargs):
    unit = kwargs.get("unit", "")
    total = sum(args)
    if unit:
        return f"{total} {unit}"
    return total

print(sum_all(2, 4, 6))
print(sum_all(2, 4, 6, unit="kg"))
