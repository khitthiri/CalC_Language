from lexer import tokenize
from calc_parser import Parser
from interpreter import Interpreter

# Read program
with open("program.calc") as f:
    code = f.read()

# Step 1: Tokenize
tokens = tokenize(code)
print(tokens)

# Step 2: Parse → AST
parser = Parser(tokens)
ast = parser.parse()

# Step 3: Execute
interpreter = Interpreter()

for node in ast:
    interpreter.visit(node)