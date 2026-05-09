from ast_nodes import *

cache = {}

def evaluate(node, env):

    key = str(node)
    if key in cache:
        return cache[key]

    # NUMBER
    if isinstance(node, Number):
        return node.value

    # VARIABLE
    if isinstance(node, Var):
        return env.get(node.name)

    # ASSIGN
    if isinstance(node, Assign):
        val = evaluate(node.value, env)
        env.set(node.name, val)
        return val

    # BINOP
    if isinstance(node, BinOp):
        l = evaluate(node.left, env)
        r = evaluate(node.right, env)

        if node.op == "+":
            result = l + r
        elif node.op == "-":
            result = l - r
        elif node.op == "*":
            result = l * r
        elif node.op == "/":
            if r == 0:
                raise ValueError("Division by zero")
            result = l / r
        elif node.op == "<":
            result = l < r
        elif node.op == ">":
            result = l > r
        elif node.op == "<=":
            result = l <= r
        elif node.op == ">=":
            result = l >= r
        elif node.op == "==":
            result = l == r
        elif node.op == "!=":
            result = l != r
        elif node.op == "and":
            result = l and r
        elif node.op == "or":
            result = l or r
        else:
            raise ValueError(f"Unknown operator: {node.op}")

        cache[key] = result
        return result

    # UNARY
    if isinstance(node, UnaryOp):
        val = evaluate(node.expr, env)

        if node.op == "-":
            return -val
        if node.op == "not":
            return not val
        else:

          raise ValueError(f"Unknown unary operator: {node.op}")

    # FUNCTIONS
    if isinstance(node, FuncCall):
        args = [evaluate(a, env) for a in node.args]

        if node.name == "min":
            return min(args)
        if node.name == "max":
            return max(args)
        if node.name == "abs":
            return abs(args[0])

        raise ValueError(f"Unknown function: {node.name}")

    raise ValueError("Invalid AST node")