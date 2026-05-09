class Environment:
    def __init__(self):
        self.vars = {}

    def set(self, name, value):
        self.vars[name] = value

    def get(self, name):
        if name not in self.vars:
            raise ValueError(f"Undefined variable: {name}")
        return self.vars[name]