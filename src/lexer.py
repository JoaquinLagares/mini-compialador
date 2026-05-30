import re

TOKEN_SPEC = [
    ('VAR', r'var\b'),
    ('PRINT', r'print\b'),
    ('NUMBER', r'\d+'),
    ('ID', r'[a-zA-Z_][a-zA-Z0-9_]*'),
    ('PLUS', r'\+'),
    ('MINUS', r'-'),
    ('MULT', r'\*'),
    ('DIV', r'/'),
    ('ASSIGN', r'='),
    ('LPAREN', r'\('),
    ('RPAREN', r'\)'),
    ('SEMICOLON', r';'),
    ('SKIP', r'[ \t\n]+'),
]

class Lexer:

    def __init__(self, code):
        self.code = code

    def tokenize(self):
        tokens = []
        pos = 0

        while pos < len(self.code):

            match = None

            for token_type, pattern in TOKEN_SPEC:

                regex = re.compile(pattern)
                match = regex.match(self.code, pos)

                if match:

                    value = match.group()

                    if token_type != "SKIP":
                        tokens.append((token_type, value))

                    pos = match.end()
                    break

            if not match:
                raise SyntaxError(
                    f"Token inválido: {self.code[pos]}"
                )

        return tokens