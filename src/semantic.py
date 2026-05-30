class SemanticAnalyzer:

    def __init__(self):
        self.symbols = {}

    def analyze(self, ast):

        for stmt in ast:

            if stmt["type"] == "var":

                name = stmt["name"]

                if name in self.symbols:

                    raise Exception(
                        f"Variable {name} redeclarada"
                    )

                self.symbols[name] = 0

                self.check_expr(stmt["expr"])

            elif stmt["type"] == "print":

                self.check_expr(stmt["expr"])

    def check_expr(self, expr):

        if isinstance(expr, int):
            return

        if isinstance(expr, str):

            if expr not in self.symbols:

                raise Exception(
                    f"Variable {expr} no declarada"
                )

            return

        op, left, right = expr

        self.check_expr(left)
        self.check_expr(right)