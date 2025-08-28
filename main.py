nextToken = ""
tokens = []
current_index = 0
resultTree = ""

def tokenize_exp(exp: str): #tokenize the expression
    global tokens
    buffer = ""
    for char in exp:
        if not char.isdigit(): 
            if buffer != "":
                tokens.append(buffer)
                buffer = ""
            tokens.append(char)
            continue
        buffer += char

    if buffer != "":
        tokens.append(buffer)
        buffer = ""
    # print("the array is: ", tokens)

def scanToken():
    global tokens, nextToken, current_index
    #check if we are at the end
    if current_index >= len(tokens):
        nextToken = ""
        return
    #scan the next token
    nextToken = tokens[current_index]
    current_index+= 1
    # return scannedToken

#parsing
class TreeNode:
    def __init__(self):
        self.children = []
    def evaluate(self):
        #Will be implemented by subclasses
        raise NotImplementedError("Subclasses must implement evaluate()")
    def print(self):
        #Will be implemented by subclasses
        raise NotImplementedError("Subclasses must implement evaluate()")

class Add(TreeNode):
    def __init__(self, left, right):
        super().__init__()
        self.children = [left, right]
    
    def evaluate(self):
        #Add the values of the left and right children
        return self.children[0].evaluate() + self.children[1].evaluate()
    
    def print(self):
        return "(" + self.children[0].print() + "+" + self.children[1].print() + ")"
   
class Subtract(TreeNode):
    def __init__(self, left, right):
        super().__init__()
        self.children = [left, right]

    def evaluate(self):
        return self.children[0].evaluate() - self.children[1].evaluate()
    
    def print(self):
        return "(" + self.children[0].print() + "-" + self.children[1].print() + ")"

class Multiply(TreeNode):
    def __init__(self, left, right):
        super().__init__()
        self.children = [left, right]

    def evaluate(self):
        return self.children[0].evaluate() * self.children[1].evaluate()
    
    def print(self):
        return "(" + self.children[0].print() + "*" + self.children[1].print() + ")"
    
class Divide(TreeNode):
    def __init__(self, left, right):
        super().__init__()
        self.children = [left, right]

    def evaluate(self):
        return self.children[0].evaluate() / self.children[1].evaluate()
    
    def print(self):
        return "(" + self.children[0].print() + "/" + self.children[1].print() + ")"

class Integer(TreeNode):
    def __init__(self, value):
        super().__init__()
        self.value = value
    
    def evaluate(self):
        return self.value
    
    def print(self):
        return str(self.value)

class Negate(TreeNode):
    def __init__(self, arg):
        super().__init__()
        self.children = [arg]

    def evaluate(self):
        return - self.children[0].evaluate()
    
    def print(self):
        return "(-" + self.children[0].print() + ")"

# E = T {+/- T}

def parse_exp():
    global nextToken
    a = parse_term()
    while True:
        if nextToken == '+':
            scanToken()
            b = parse_term()
            a = Add(a, b)
            if a is None:
                return None
        elif nextToken == '-':
            scanToken()
            b = parse_term()
            a = Subtract(a, b)
            if a is None:
                return None
        else:
            return a

#  T = F {*/ F}
def parse_term():
    global nextToken
    a = parse_factor()
    while True:
        if nextToken == '*':
            scanToken()
            b = parse_factor()
            a = Multiply(a, b)
            if a is None:
                return None
        elif nextToken == '/':
            scanToken()
            b = parse_factor()
            a = Divide(a, b)
            if a is None:
                return None
        else:
            return a

def parse_factor():
    global nextToken
    if nextToken.isdigit():
        value = int(nextToken)
        node = Integer(value)
        scanToken()
        return node
    elif nextToken == '(':
        scanToken()
        a = parse_exp()
        if a is None:
            return None
        if nextToken == ')':
            scanToken()
            return a
        else:
            return None
    elif nextToken == '-':
        scanToken()
        factor = parse_factor()
        if factor is None:
            return None
        return Negate(factor)

def main():
    global nextToken, resultTree
    import sys
    n = len(sys.argv)
    if n < 2:
        # print("yo where's the expression??")
        return
    exp = str(sys.argv[1])
    
    tokenize_exp(exp)
    scanToken()
    resultTree = parse_exp()
    if resultTree is not None:
        print(resultTree.print())
    print("Result:", resultTree.evaluate())

main()
# 22*(3+1)
# terminal: python3 main.py "22+(33*2)"


#call scanToken() for the first time --> first token will be in nextToken