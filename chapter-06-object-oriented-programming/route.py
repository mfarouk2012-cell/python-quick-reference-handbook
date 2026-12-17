class Base:
    def tag(self):
        return "B"
class Left(Base):
    def tag(self):
        return "L" + super().tag()
class Right(Base):
    def tag(self):
        return "R"
class Both(Left, Right):
    pass

print(Left().tag(), Both().tag())
