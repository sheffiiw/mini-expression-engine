class Number:
    def __init__(self, value):
        self.value = value


class Var:
    def __init__(self, name):
        self.name = name


class BinOp:
    def __init__(self, left, op, right):
        self.left = left
        self.op = op
        self.right = right


class UnaryOp:
    def __init__(self, op, expr):
        self.op = op
        self.expr = expr


class Assign:
    def __init__(self, name, value):
        self.name = name
        self.value = value


class FuncCall:
    def __init__(self, name, args):
        self.name = name
        self.args = args