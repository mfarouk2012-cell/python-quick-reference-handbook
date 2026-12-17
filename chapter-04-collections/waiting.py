from collections import deque
line = deque(["A", "B"])
line.append("C")
print(line.popleft())
print(line.pop())
print(list(line))
