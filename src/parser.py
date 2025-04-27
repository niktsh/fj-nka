from lexer import TokenType

class RegularNode:
    def __init__(self, body):
        self.body = body

class AlternativeNode:
    def __init__(self, left, right):
        self.left = left
        self.right = right

class SequenceNode:
    def __init__(self, elements):
        self.elements = elements

class ElementNode:
    def __init__(self, content):
        self.content = content

class SymbolNode:
    def __init__(self, value):
        self.value = value

class BracedGroupNode:
    def __init__(self, content, open_brace=None, close_brace=None):
        self.content = content
        self.open_brace = open_brace
        self.close_brace = close_brace
        
class BracketGroupNode:
    def __init__(self, content):
        self.content = content

class ParenGroupNode:
    def __init__(self, content):
        self.content = content

class EpsilonNode:
    def __init__(self):
        self.type = 'epsilon'

class Parser:
    def __init__(self, lexer):
        self.lexer = lexer
        self.current_token = self.lexer.get_next_token()

    def eat(self, token_type):
        if self.current_token.type == token_type:
            token = self.current_token
            self.current_token = self.lexer.get_next_token()
            return token
        raise Exception(f"Expected {token_type}, got {self.current_token.type}")

    def parse(self):
        return RegularNode(self.alternative())

    def alternative(self):
        left = self.sequence()
        if self.current_token.type == TokenType.PIPE:
            self.eat(TokenType.PIPE)
            right = self.alternative()
            return AlternativeNode(left, right)
        return left

    def sequence(self):
        elements = []
        while self.current_token.type in {TokenType.LCBRA, TokenType.LBRACK, TokenType.LPAREN, TokenType.SYMBOL}:
            elements.append(self.element())

        if not elements:
            return EpsilonNode()
        else:
            return SequenceNode(elements)

    def element(self):
        if self.current_token.type == TokenType.LCBRA:
            self.eat(TokenType.LCBRA)
            content = self.parse()
            self.eat(TokenType.RCBRA)
            return ElementNode(BracedGroupNode(content))
        
        elif self.current_token.type == TokenType.LBRACK:
            self.eat(TokenType.LBRACK)
            content = self.parse()
            self.eat(TokenType.RBRACK)
            return ElementNode(BracketGroupNode(content))
        
        elif self.current_token.type == TokenType.LPAREN:
            self.eat(TokenType.LPAREN)
            content = self.parse()
            self.eat(TokenType.RPAREN)
            return ElementNode(ParenGroupNode(content))
        
        else:
            token = self.eat(TokenType.SYMBOL)
            return ElementNode(SymbolNode(token.value))
