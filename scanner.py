import sys
from sly import Lexer


class MatrixLexer(Lexer):

    tokens = {
        'ID', 'INTNUM', 'FLOATNUM', 'STRING',
        'PLUS', 'MINUS', 'TIMES', 'DIVIDE',
        'DOTADD', 'DOTSUB', 'DOTMUL', 'DOTDIV',
        'ASSIGN', 'ADDASSIGN', 'SUBASSIGN',
        'MULASSIGN', 'DIVASSIGN',
        'LT', 'GT', 'LE', 'GE', 'NE', 'EQ',
        'LPAREN', 'RPAREN',
        'LBRACKET', 'RBRACKET',
        'LBRACE', 'RBRACE',
        'COLON', 'TRANSPOSE', 'COMMA', 'SEMI',
        'IF', 'ELSE', 'FOR', 'WHILE',
        'BREAK', 'CONTINUE', 'RETURN',
        'EYE', 'ZEROS', 'ONES', 'PRINT'
    }

    keywords = {
        'if': 'IF',
        'else': 'ELSE',
        'for': 'FOR',
        'while': 'WHILE',
        'break': 'BREAK',
        'continue': 'CONTINUE',
        'return': 'RETURN',
        'eye': 'EYE',
        'zeros': 'ZEROS',
        'ones': 'ONES',
        'print': 'PRINT'
    }

    ignore = ' \t\r'

    @_(r'\.\+')
    def DOTADD(self, t):
        return t

    @_(r'\.-')
    def DOTSUB(self, t):
        return t

    @_(r'\.\*')
    def DOTMUL(self, t):
        return t

    @_(r'\./')
    def DOTDIV(self, t):
        return t

    @_(r'\+=')
    def ADDASSIGN(self, t):
        return t

    @_(r'-=')
    def SUBASSIGN(self, t):
        return t

    @_(r'\*=')
    def MULASSIGN(self, t):
        return t

    @_(r'/=')
    def DIVASSIGN(self, t):
        return t

    @_(r'<=')
    def LE(self, t):
        return t

    @_(r'>=')
    def GE(self, t):
        return t

    @_(r'!=')
    def NE(self, t):
        return t

    @_(r'==')
    def EQ(self, t):
        return t

    @_(r'(\d+\.\d*|\.\d+)([eE][+-]?\d+)?|\d+[eE][+-]?\d+')
    def FLOATNUM(self, t):
        return t

    @_(r'\d+')
    def INTNUM(self, t):
        return t

    @_(r'"([^"\\\n]|\\.)*"')
    def STRING(self, t):
        return t

    @_(r'"[^"\n]*(?=\n|$)')
    def ignore_unclosed_string(self, t):
        print(
            f"Blad leksykalny w linii {t.lineno}: "
            f"niezamkniety string: {t.value!r}"
        )

    @_(r'[a-zA-Z_][a-zA-Z0-9_]*')
    def ID(self, t):
        t.type = self.keywords.get(t.value, 'ID')
        return t

    PLUS = r'\+'
    MINUS = r'-'
    TIMES = r'\*'
    DIVIDE = r'/'

    ASSIGN = r'='

    LT = r'<'
    GT = r'>'

    LPAREN = r'\('
    RPAREN = r'\)'

    LBRACKET = r'\['
    RBRACKET = r'\]'

    LBRACE = r'\{'
    RBRACE = r'\}'

    COLON = r':'
    TRANSPOSE = r"'"

    COMMA = r','
    SEMI = r';'

    @_(r'\n+')
    def ignore_newline(self, t):
        self.lineno += len(t.value)

    @_(r'\#[^\n]*')
    def ignore_comment(self, t):
        pass

    def error(self, t):
        print(
            f"Blad leksykalny w linii {self.lineno}: "
            f"nieoczekiwany znak {t.value[0]!r}"
        )
        self.index += 1


DISPLAY_NAMES = {
    'ASSIGN': '=',
    'LPAREN': '(',
    'RPAREN': ')',
    'LBRACKET': '[',
    'RBRACKET': ']',
    'LBRACE': '{',
    'RBRACE': '}',
    'COLON': ':',
    'TRANSPOSE': "'",
    'COMMA': ',',
    'SEMI': ';'
}


def main():
    lexer = MatrixLexer()

    if len(sys.argv) > 1:
        filename = sys.argv[1]

        try:
            with open(filename, 'r', encoding='utf-8') as file:
                source = file.read()
        except OSError as error:
            print(f"Nie mozna otworzyc pliku {filename!r}: {error}")
            sys.exit(1)
    else:
        source = sys.stdin.read()

    for token in lexer.tokenize(source):
        token_name = DISPLAY_NAMES.get(token.type, token.type)
        print(f"({token.lineno}): {token_name}({token.value})")


if __name__ == '__main__':
    main()