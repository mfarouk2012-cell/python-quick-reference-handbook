text = "café"
data = text.encode("utf-8")
print(len(text), len(data))
print(data.hex(" "))
print(data.decode("utf-8") == text)
