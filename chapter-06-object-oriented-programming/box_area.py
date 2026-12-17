class Box:
    def __init__(self, w, h):
        self.width = w
        self.height = h

    @property
    def area(self):
        return self.width * self.height

box = Box(3, 4)
first = box.area
box.width = 5
print(first, box.area)
