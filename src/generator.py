class PythonGenerator:

    def generate(self, ast):

        lines = []

        for stmt in ast:

            if stmt["type"] == "var":

                lines.append(
                    f"{stmt['name']} = {self.expr(stmt['expr'])}"
                )

            elif stmt["type"] == "print":

                lines.append(
                    f"print({self.expr(stmt['expr'])})"
                )

        return "\n".join(lines)

    def expr(self, expr):

        if isinstance(expr, int):
            return str(expr)

        if isinstance(expr, str):
            return expr

        op, left, right = expr

        return (
            f"({self.expr(left)} {op} {self.expr(right)})"
        )