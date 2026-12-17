class OK:
    def render(self):
        return "Ready"

class Busy:
    def render(self):
        return "Wait"

def show(item):
    return item.render()

print(show(OK()), show(Busy()))
