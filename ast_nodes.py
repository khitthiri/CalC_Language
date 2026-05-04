class Number:
    def __init__(self, value):
        self.value = value

class Variable:
    def __init__(self, name):
        self.name = name

class BinaryOp:
    def __init__(self, left, op, right):
        self.left = left
        self.op = op
        self.right = right

class Assign:
    def __init__(self, name, value):
        self.name = name
        self.value = value

class Print:
    def __init__(self, value):
        self.value = value

class If:
    def __init__(self, condition, body):
        self.condition = condition
        self.body = body

class While:
    def __init__(self, condition, body):
        self.condition = condition
        self.body = body

class Function:
    def __init__(self, name, params, body):
        self.name = name
        self.params = params
        self.body = body

class Return:
    def __init__(self, value):
        self.value = value

class Call:
    def __init__(self, name, args):
        self.name = name
        self.args = args