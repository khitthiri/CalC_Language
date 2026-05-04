import re

TOKEN_SPEC = [
    ('NUMBER', r'\d+'),
    ('LET', r'let'),
    ('PRINT', r'print'),
    ('IF', r'if'),
    ('WHILE', r'while'),
    ('FUNC', r'func'),
    ('RETURN', r'return'),
    ('EQ', r'=='),
    ('OP', r'[+\-*/<>]'),
    ('ASSIGN', r'='),
    ('COMMA', r','),
    ('LPAREN', r'\('),
    ('RPAREN', r'\)'),
    ('LBRACE', r'\{'),
    ('RBRACE', r'\}'),
    ('ID', r'[a-zA-Z_]\w*'),
    ('SKIP', r'[ \t\n]+'),
]

TOK_REGEX = '|'.join(f'(?P<{name}>{pattern})' for name, pattern in TOKEN_SPEC)

def tokenize(code):
    tokens = []

    for match in re.finditer(TOK_REGEX, code):
        kind = match.lastgroup
        value = match.group()

        if kind == 'NUMBER':
            value = int(value)
        elif kind == 'SKIP':
            continue

        tokens.append((kind, value))

    return tokens