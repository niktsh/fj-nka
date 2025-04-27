from enum import Enum, auto

class TokenType(Enum):
    SYMBOL = auto()
    PIPE = auto()
    LCBRA = auto()  # {
    RCBRA = auto()  # }
    LBRACK = auto() # [
    RBRACK = auto() # ]
    LPAREN = auto() # (
    RPAREN = auto() # )
    EPSILON = auto()
    EOF = auto()

class Token:
    def __init__(self, type, value=None):
        self.type = type
        self.value = value

    def __repr__(self):
        return f"Token({self.type}, {repr(self.value)})" if self.value else f"Token({self.type})"

class Lexer:
    def __init__(self, input_text):
        self.text = input_text
        self.pos = 0
        self.current_char = self.text[self.pos] if self.text else None

    def advance(self):
        self.pos += 1
        self.current_char = self.text[self.pos] if self.pos < len(self.text) else None

    def get_next_token(self):
        while self.current_char is not None:
            if self.current_char.isspace():
                self.advance()
                continue

            if self.current_char == '|':
                self.advance()
                return Token(TokenType.PIPE)

            if self.current_char == '{':
                self.advance()
                return Token(TokenType.LCBRA, '{')

            if self.current_char == '}':
                self.advance()
                return Token(TokenType.RCBRA, '}')

            if self.current_char == '[':
                self.advance()
                return Token(TokenType.LBRACK, '[')

            if self.current_char == ']':
                self.advance()
                return Token(TokenType.RBRACK, ']')

            if self.current_char == '(':
                self.advance()
                return Token(TokenType.LPAREN, '(')

            if self.current_char == ')':
                self.advance()
                return Token(TokenType.RPAREN, ')')

            if self.current_char.isalnum():
                char = self.current_char
                self.advance()
                return Token(TokenType.SYMBOL, char)

            raise Exception(f"Invalid character: {self.current_char}")

        return Token(TokenType.EOF)