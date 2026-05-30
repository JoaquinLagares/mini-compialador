from lexer import Lexer
from parser import Parser
from semantic import SemanticAnalyzer
from generator import PythonGenerator


def print_ast(expr, level=0):
    indent = "   " * level

    if isinstance(expr, int):
        print(indent + str(expr))
        return

    if isinstance(expr, str):
        print(indent + expr)
        return

    op, left, right = expr

    print(indent + op)

    print_ast(left, level + 1)
    print_ast(right, level + 1)


with open("examples/ejemplos.mc", "r") as f:
    code = f.read()

print("\n====================")
print("CODIGO FUENTE")
print("====================")
print(code)

lexer = Lexer(code)
tokens = lexer.tokenize()

print("\n====================")
print("TOKENS")
print("====================")

for token in tokens:
    print(token)

parser = Parser(tokens)
ast = parser.parse()

print("\n====================")
print("AST INTERNO")
print("====================")
print(ast)

print("\n====================")
print("ARBOL SINTACTICO")
print("====================")

for stmt in ast:

    if stmt["type"] == "var":

        print(f"\nDECLARACION -> {stmt['name']}")

        print_ast(stmt["expr"])

    elif stmt["type"] == "print":

        print("\nPRINT")

        print_ast(stmt["expr"])

semantic = SemanticAnalyzer()
semantic.analyze(ast)

print("\n====================")
print("ANALISIS SEMANTICO")
print("====================")
print("SEMANTICA OK")

generator = PythonGenerator()

python_code = generator.generate(ast)

print("\n====================")
print("CODIGO PYTHON GENERADO")
print("====================")
print(python_code)

with open("output.py", "w") as f:
    f.write(python_code)

print("\n====================")
print("COMPILACION EXITOSA")
print("====================")
print("Archivo output.py generado")