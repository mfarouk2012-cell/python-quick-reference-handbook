left = {"x": 1}
right = {"x": 2, "y": 3}
point = left | right
data = {"point": point}
print(data["point"]["x"], point["y"])
print(left)
