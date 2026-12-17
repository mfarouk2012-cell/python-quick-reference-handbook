class Badge:
    def render(self):
        return "Ready"

class Panel:
    def __init__(self, badge):
        self.badge = badge
    def text(self):
        return "[" + self.badge.render() + "]"

panel = Panel(Badge())
print(panel.text())
