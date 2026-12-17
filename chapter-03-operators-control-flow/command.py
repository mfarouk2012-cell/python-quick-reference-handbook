command = ("move", 2)
match command:
    case ("move", steps):
        print("Move", steps)
    case ("stop",):
        print("Stop")
    case _:
        print("Unknown")
