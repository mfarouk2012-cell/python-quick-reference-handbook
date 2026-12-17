command = ("move", 0)
match command:
    case ("move", n) if n > 0:
        print("Move", n)
    case ("move", _):
        print("Invalid step")
    case _:
        print("Other command")
