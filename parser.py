from ast_nodes import *

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def peek(self):
        if self.pos < len(self.tokens):
            return self.tokens[self.pos]
        return None

    def advance(self):
        tok = self.peek()
        self.pos += 1
        return tok

    # ENTRY POINT
    def parse(self):
        return self.assignment()

    # assignment → IDENT "=" expression | logic_or
    def assignment(self):
        if self.peek() and self.peek()[0] == "IDENT":
            if self.pos + 1 < len(self.tokens) and self.tokens[self.pos+1][1] == "=":
                name = self.advance()[1]
                self.advance()  # '='
                value = self.assignment()
                return Assign(name, value)
        return self.logic_or()

    def logic_or(self):
        node = self.logic_and()
        while self.peek() and self.peek()[1] == "or":
            op = self.advance()[1]
            right = self.logic_and()
            node = BinOp(node, op, right)
        return node

    def logic_and(self):
        node = self.equality()
        while self.peek() and self.peek()[1] == "and":
            op = self.advance()[1]
            right = self.equality()
            node = BinOp(node, op, right)
        return node

    def equality(self):
        node = self.comparison()
        while self.peek() and self.peek()[1] in ("==", "!="):
            op = self.advance()[1]
            right = self.comparison()
            node = BinOp(node, op, right)
        return node

    def comparison(self):
        node = self.term()
        while self.peek() and self.peek()[1] in (">", "<", ">=", "<="):
            op = self.advance()[1]
            right = self.term()
            node = BinOp(node, op, right)
        return node

    def term(self):
        node = self.factor()
        while self.peek() and self.peek()[1] in ("+", "-"):
            op = self.advance()[1]
            right = self.factor()
            node = BinOp(node, op, right)
        return node

    def factor(self):
        node = self.unary()
        while self.peek() and self.peek()[1] in ("*", "/"):
            op = self.advance()[1]
            right = self.unary()
            node = BinOp(node, op, right)
        return node

    def unary(self):
        if self.peek() and self.peek()[1] in ("-", "not"):
            op = self.advance()[1]
            expr = self.unary()
            return UnaryOp(op, expr)
        return self.primary()

    def primary(self):
        tok = self.peek()

        if tok[0] == "NUMBER":
            self.advance()
            return Number(tok[1])

        if tok[0] == "IDENT":
            name = self.advance()[1]

            # function call
            if self.peek() and self.peek()[1] == "(":
                self.advance()  # '('
                args = []

                if self.peek() and self.peek()[1] != ")":
                    args.append(self.parse())
                    while self.peek() and self.peek()[1] == ",":
                        self.advance()
                        args.append(self.parse())

                if not self.peek() or self.peek()[1] != ")":
                    raise ValueError("Missing closing parenthesis")

                self.advance()  # ')'
                return FuncCall(name, args)

            return Var(name)

        if tok[1] == "(":
            self.advance()
            expr = self.parse()
            if not self.peek() or self.peek()[1] != ")":
                raise ValueError("Missing ')'")
            self.advance()
            return expr

        raise ValueError(f"Unexpected token: {tok}")