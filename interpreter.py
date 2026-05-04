from ast_nodes import *

# 🔥 This handles "return" properly across nested blocks
class ReturnSignal(Exception):
    def __init__(self, value):
        self.value = value


class Interpreter:
    def __init__(self):
        self.variables = {}
        self.functions = {}

    def visit(self, node, scope=None):
        if scope is None:
            scope = self.variables

        # -------------------
        # Number
        # -------------------
        if isinstance(node, Number):
            return node.value

        # -------------------
        # Variable
        # -------------------
        elif isinstance(node, Variable):
            if node.name in scope:
                return scope[node.name]
            elif node.name in self.variables:
                return self.variables[node.name]
            else:
                raise Exception(f"Undefined variable: {node.name}")

        # -------------------
        # Binary Operation
        # -------------------
        elif isinstance(node, BinaryOp):
            left = self.visit(node.left, scope)
            right = self.visit(node.right, scope)

            if node.op == '+': return left + right
            if node.op == '-': return left - right
            if node.op == '*': return left * right
            if node.op == '/': return left / right
            if node.op == '>': return left > right
            if node.op == '<': return left < right
            if node.op == '==': return left == right

        # -------------------
        # Assignment
        # -------------------
        elif isinstance(node, Assign):
            value = self.visit(node.value, scope)
            scope[node.name] = value

        # -------------------
        # Print
        # -------------------
        elif isinstance(node, Print):
            value = self.visit(node.value, scope)
            print(value)

        # -------------------
        # If
        # -------------------
        elif isinstance(node, If):
            if self.visit(node.condition, scope):
                for stmt in node.body:
                    self.visit(stmt, scope)

        # -------------------
        # While
        # -------------------
        elif isinstance(node, While):
            while self.visit(node.condition, scope):
                for stmt in node.body:
                    self.visit(stmt, scope)

        # -------------------
        # Function Definition
        # -------------------
        elif isinstance(node, Function):
            self.functions[node.name] = node

        # -------------------
        # Function Call
        # -------------------
        elif isinstance(node, Call):
            if node.name not in self.functions:
                raise Exception(f"Undefined function: {node.name}")

            func = self.functions[node.name]

            # Create local scope
            new_scope = {}

            # Assign parameters
            for param, arg in zip(func.params, node.args):
                new_scope[param] = self.visit(arg, scope)

            # Execute function body
            try:
                for stmt in func.body:
                    self.visit(stmt, new_scope)
            except ReturnSignal as r:
                return r.value

        # -------------------
        # Return (CRITICAL FIX)
        # -------------------
        elif isinstance(node, Return):
            value = self.visit(node.value, scope)
            raise ReturnSignal(value)

        # -------------------
        # Unknown Node
        # -------------------
        else:
            raise Exception(f"Unknown node: {node}")