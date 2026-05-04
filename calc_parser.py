from ast_nodes import *

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def peek(self):
        if self.pos < len(self.tokens):
            return self.tokens[self.pos]
        return None

    def eat(self, kind):
        token = self.peek()
        if token and token[0] == kind:
            self.pos += 1
            return token
        raise Exception(f"Expected {kind}, got {token}")

    # ---- Expressions ----
    def factor(self):
        token = self.peek()

        if token[0] == 'NUMBER':
            self.eat('NUMBER')
            return Number(token[1])

        elif token[0] == 'ID':
            name = self.eat('ID')[1]

            # Function call
            if self.peek() and self.peek()[0] == 'LPAREN':
                self.eat('LPAREN')
                args = []

                if self.peek()[0] != 'RPAREN':
                    args.append(self.expr())
                    while self.peek()[0] == 'COMMA':
                        self.eat('COMMA')
                        args.append(self.expr())

                self.eat('RPAREN')
                return Call(name, args)

            return Variable(name)

    def term(self):
        node = self.factor()

        while self.peek() and self.peek()[1] in ('*', '/'):
            op = self.eat('OP')[1]
            node = BinaryOp(node, op, self.factor())

        return node

    def expr(self):
        node = self.term()

        while self.peek() and self.peek()[1] in ('+', '-', '<', '>'):
            op = self.eat('OP')[1]
            node = BinaryOp(node, op, self.term())

        return node

    # ---- Statements ----
    def statement(self):
        token = self.peek()

        if token[0] == 'LET':
            self.eat('LET')
            name = self.eat('ID')[1]
            self.eat('ASSIGN')
            value = self.expr()
            return Assign(name, value)

        elif token[0] == 'PRINT':
            self.eat('PRINT')
            value = self.expr()
            return Print(value)
        
        elif token[0] == 'IF':
            self.eat('IF')
            cond = self.condition()
            body = self.block()
            return If(cond, body)

        elif token[0] == 'WHILE':
            self.eat('WHILE')
            cond = self.condition()
            body = self.block()
            return While(cond, body)
        
        elif token[0] == 'FUNC':
            self.eat('FUNC')
            name = self.eat('ID')[1]

            self.eat('LPAREN')
            params = []

            if self.peek()[0] != 'RPAREN':
                params.append(self.eat('ID')[1])
                while self.peek()[0] == 'COMMA':
                    self.eat('COMMA')
                    params.append(self.eat('ID')[1])

            self.eat('RPAREN')

            body = self.block()
            return Function(name, params, body)
        
        elif token[0] == 'RETURN':
            self.eat('RETURN')
            value = self.expr()
            return Return(value)

        else:
            raise Exception(f"Unknown statement: {token}")

    def parse(self):
        statements = []

        while self.peek():
            statements.append(self.statement())

        return statements
    
    def condition(self):
        left = self.expr()

        if self.peek() and self.peek()[0] == 'EQ':
            self.eat('EQ')
            right = self.expr()
            return BinaryOp(left, '==', right)

        return left
    
    def block(self):
        statements = []

        self.eat('LBRACE')

        while self.peek() and self.peek()[0] != 'RBRACE':
            statements.append(self.statement())

        self.eat('RBRACE')
        return statements