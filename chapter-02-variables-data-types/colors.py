raw = " red, blue "
parts = []
for color in raw.split(","):
    parts.append(color.strip())
print(parts)
print("/".join(parts))
