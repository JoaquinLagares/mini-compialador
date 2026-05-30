class Parser:

    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def current(self):
        if self.pos < len(self.tokens):
            return self.tokens[self.pos]
        return None

    def eat(self, token_type):

        token = self.current()

        if token and token[0] == token_type:
            self.pos += 1
            return token

        raise SyntaxError(
            f"Se esperaba {token_type}"
        )

    def parse(self):

        statements = []

        while self.current():
            statements.append(self.statement())

        return statements

    def statement(self):

        token = self.current()

        if token[0] == "VAR":
            return self.declaration()

        elif token[0] == "PRINT":
            return self.print_stmt()

        else:
            raise SyntaxError(
                "Sentencia inválida"
            )

    def declaration(self):

        self.eat("VAR")

        name = self.eat("ID")[1]

        self.eat("ASSIGN")

        expr = self.expression()

        self.eat("SEMICOLON")

        return {
            "type": "var",
            "name": name,
            "expr": expr
        }

    def print_stmt(self):

        self.eat("PRINT")
        self.eat("LPAREN")

        expr = self.expression()

        self.eat("RPAREN")
        self.eat("SEMICOLON")

        return {
            "type": "print",
            "expr": expr
        }

    def expression(self):

        left = self.term()

        while self.current() and self.current()[0] in (
            "PLUS",
            "MINUS"
        ):

            op = self.eat(self.current()[0])[1]

            right = self.term()

            left = (
                op,
                left,
                right
            )

        return left

    def term(self):

        left = self.factor()

        while self.current() and self.current()[0] in (
            "MULT",
            "DIV"
        ):

            op = self.eat(self.current()[0])[1]

            right = self.factor()

            left = (
                op,
                left,
                right
            )

        return left

    def factor(self):

        token = self.current()

        if token[0] == "NUMBER":
            self.eat("NUMBER")
            return int(token[1])

        elif token[0] == "ID":
            self.eat("ID")
            return token[1]

        elif token[0] == "LPAREN":

            self.eat("LPAREN")

            expr = self.expression()

            self.eat("RPAREN")

            return expr

        raise SyntaxError("Factor inválido")