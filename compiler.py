from __future__ import annotations

import sys
from dataclasses import dataclass
from enum import Enum

type Code = str
type Problem = str
type Line = int
type Position = int
type Level = int
type Arity = int
type ExitCode = int


class Kind(Enum):
    NAME = "name"
    NUMBER = "number"
    STRING = "string"
    SYMBOL = "symbol"
    BAD = "bad"
    END = "end"


class Place(Enum):
    STRAIGHT = "straight"
    LOOP = "loop"


@dataclass(frozen=True, slots=True)
class Token:
    kind: Kind
    text: str
    line: Line


@dataclass(frozen=True, slots=True)
class Number:
    text: str


@dataclass(frozen=True, slots=True)
class String:
    text: str


@dataclass(frozen=True, slots=True)
class Variable:
    name: Token


@dataclass(frozen=True, slots=True)
class Call:
    name: Token
    arguments: list[Expression]


@dataclass(frozen=True, slots=True)
class ListOf:
    items: list[Expression]


@dataclass(frozen=True, slots=True)
class Index:
    items: Expression
    count: Expression


@dataclass(frozen=True, slots=True)
class Negative:
    value: Expression


@dataclass(frozen=True, slots=True)
class Not:
    value: Expression


@dataclass(frozen=True, slots=True)
class Binary:
    operator: str
    left: Expression
    right: Expression


type Expression = Number | String | Variable | Call | ListOf | Index | Negative | Not | Binary


@dataclass(frozen=True, slots=True)
class Assign:
    name: Token
    value: Expression


@dataclass(frozen=True, slots=True)
class Return:
    value: Expression


@dataclass(frozen=True, slots=True)
class While:
    condition: Expression
    body: list[Statement]


@dataclass(frozen=True, slots=True)
class If:
    condition: Expression
    body: list[Statement]
    other: list[Statement]


type Statement = Assign | Return | While | If | Call


@dataclass(frozen=True, slots=True)
class Constant:
    name: Token
    value: Expression


@dataclass(frozen=True, slots=True)
class Function:
    name: Token
    params: list[Token]
    body: list[Statement]


@dataclass(frozen=True, slots=True)
class Program:
    constants: list[Constant]
    functions: list[Function]


@dataclass(frozen=True, slots=True)
class Globals:
    constants: dict[str, Expression]
    arities: dict[str, Arity]


KEYWORDS: list[str] = ["const", "def", "if", "elif", "else", "while", "return", "and", "or", "not"]
ESCAPES: dict[str, str] = {"n": "\n", "t": "\t", "r": "\r", "\\": "\\", "'": "'", "\"": "\""}
QUOTES: dict[str, Code] = {"\n": "\\n", "\t": "\\t", "\r": "\\r", "\\": "\\\\", "\"": "\\\""}
LEVELS: dict[str, Level] = {"or": 1, "and": 2, "==": 3, "!=": 3, "<": 3, ">": 3, "<=": 3, ">=": 3, "+": 4, "-": 4, "*": 5, "/": 5, "%": 5}
BUILTINS: dict[str, Arity] = {"cons": 2, "car": 1, "cdr": 1, "puts": 1}

PRELUDE: Code = """import sys

class Cell:
    def __init__(self, car, cdr):
        self.car = car
        self.cdr = cdr

def cons_(car, cdr):
    return Cell(car, cdr)

def car_(cell):
    return cell.car

def cdr_(cell):
    return cell.cdr

def puts_(text):
    out = []
    while text != 0:
        out.append(chr(text.car))
        text = text.cdr
    print(''.join(out))
    return 0

def linked(values):
    out = 0
    for value in reversed(values):
        out = Cell(value, out)
    return out

def string(value):
    return linked(list(map(ord, value)))

def index(cells, count):
    for step in range(count):
        cells = cells.cdr
    return cells.car

"""

START: Code = "sys.exit(main_(linked(list(map(string, sys.argv[1:])))))"


def letter(char: str) -> bool:
    return "a" <= char <= "z" or "A" <= char <= "Z" or char == "_"


def digit(char: str) -> bool:
    return "0" <= char <= "9"


class Lexer:
    def __init__(self, source: str) -> None:
        self.source: str = source
        self.position: Position = 0
        self.line: Line = 1

    def peek(self) -> str:
        return self.source[self.position:self.position + 1]

    def take(self) -> str:
        char: str = self.peek()
        if char == "\n":
            self.line += 1
        self.position += 1
        return char

    def lex(self) -> list[Token]:
        tokens: list[Token] = []
        while self.peek() != "":
            char: str = self.peek()
            if char in " \t\r\n":
                self.take()
            elif char == "#":
                while self.peek() != "\n" and self.peek() != "":
                    self.take()
            else:
                tokens.append(self.token(char))
        tokens.append(Token(Kind.END, "the end", self.line))
        return tokens

    def token(self, char: str) -> Token:
        if letter(char):
            return self.word()
        elif digit(char):
            return self.number()
        elif char == "\"":
            return self.string()
        elif char == "'":
            return self.character()
        else:
            return self.symbol()

    def word(self) -> Token:
        out: str = ""
        while letter(self.peek()) or digit(self.peek()):
            out += self.take()
        return Token(Kind.NAME, out, self.line)

    def number(self) -> Token:
        out: str = ""
        while digit(self.peek()):
            out += self.take()
        return Token(Kind.NUMBER, str(int(out)), self.line)

    def escaped(self) -> str:
        char: str = self.take()
        if char == "\\":
            return ESCAPES.get(self.take(), "")
        else:
            return char

    def string(self) -> Token:
        line: Line = self.line
        out: str = ""
        self.take()
        while self.peek() != "\"" and self.peek() != "":
            char: str = self.escaped()
            if char == "":
                return Token(Kind.BAD, "a bad escape", line)
            else:
                out += char
        if self.take() == "\"":
            return Token(Kind.STRING, out, line)
        else:
            return Token(Kind.BAD, "an unclosed string", line)

    def character(self) -> Token:
        line: Line = self.line
        self.take()
        char: str = self.escaped()
        if char != "" and self.take() == "'":
            return Token(Kind.NUMBER, str(ord(char)), line)
        else:
            return Token(Kind.BAD, "a bad character", line)

    def symbol(self) -> Token:
        char: str = self.take()
        if char in "=!<>" and self.peek() == "=":
            return Token(Kind.SYMBOL, char + self.take(), self.line)
        else:
            return Token(Kind.SYMBOL, char, self.line)


class Parser:
    def __init__(self, tokens: list[Token]) -> None:
        self.tokens: list[Token] = tokens
        self.position: Position = 0
        self.problem: Problem = ""

    def peek(self) -> Token:
        return self.tokens[self.position]

    def ended(self) -> bool:
        return self.peek().kind == Kind.END

    def next_is(self, text: str) -> bool:
        token: Token = self.peek()
        return (token.kind == Kind.NAME or token.kind == Kind.SYMBOL) and token.text == text

    def take(self) -> Token:
        token: Token = self.peek()
        self.position += 1
        return token

    def report(self, wanted: str) -> None:
        if self.problem == "":
            token: Token = self.peek()
            self.problem = f"line {token.line}: expected {wanted} but found {token.text}"
        self.position = len(self.tokens) - 1

    def expect(self, text: str) -> None:
        if self.next_is(text):
            self.take()
        else:
            self.report(text)

    def name(self) -> Token:
        token: Token = self.peek()
        if token.kind == Kind.NAME and token.text not in KEYWORDS:
            self.take()
        else:
            self.report("a name")
        return token

    def program(self) -> Program:
        constants: list[Constant] = []
        functions: list[Function] = []
        while not self.ended():
            if self.next_is("const"):
                constants.append(self.constant())
            else:
                functions.append(self.function())
        return Program(constants, functions)

    def constant(self) -> Constant:
        self.take()
        name: Token = self.name()
        self.expect("=")
        if self.next_is("-"):
            self.take()
            return Constant(name, Negative(self.number()))
        else:
            return Constant(name, self.number())

    def number(self) -> Number:
        token: Token = self.peek()
        if token.kind == Kind.NUMBER:
            self.take()
        else:
            self.report("a number")
        return Number(token.text)

    def function(self) -> Function:
        self.expect("def")
        name: Token = self.name()
        self.expect("(")
        params: list[Token] = []
        while not self.next_is(")") and not self.ended():
            params.append(self.name())
            if not self.next_is(")"):
                self.expect(",")
        self.expect(")")
        return Function(name, params, self.block())

    def block(self) -> list[Statement]:
        self.expect("{")
        statements: list[Statement] = []
        while not self.next_is("}") and not self.ended():
            statements.append(self.statement())
        self.expect("}")
        return statements

    def statement(self) -> Statement:
        if self.next_is("return"):
            self.take()
            return Return(self.expression())
        elif self.next_is("while"):
            self.take()
            condition: Expression = self.expression()
            return While(condition, self.block())
        elif self.next_is("if"):
            return self.branch()
        else:
            name: Token = self.name()
            if self.next_is("="):
                self.take()
                return Assign(name, self.expression())
            else:
                self.expect("(")
                return Call(name, self.items(")"))

    def branch(self) -> If:
        self.take()
        condition: Expression = self.expression()
        body: list[Statement] = self.block()
        if self.next_is("elif"):
            return If(condition, body, [self.branch()])
        elif self.next_is("else"):
            self.take()
            return If(condition, body, self.block())
        else:
            return If(condition, body, [])

    def items(self, close: str) -> list[Expression]:
        out: list[Expression] = []
        while not self.next_is(close) and not self.ended():
            out.append(self.expression())
            if not self.next_is(close):
                self.expect(",")
        self.expect(close)
        return out

    def level(self) -> Level:
        token: Token = self.peek()
        if token.kind == Kind.NAME or token.kind == Kind.SYMBOL:
            return LEVELS.get(token.text, 0)
        else:
            return 0

    def expression(self) -> Expression:
        return self.binary(1)

    def binary(self, least: Level) -> Expression:
        left: Expression = self.prefix()
        while self.level() >= least:
            level: Level = self.level()
            operator: str = self.take().text
            left = Binary(operator, left, self.binary(level + 1))
        return left

    def prefix(self) -> Expression:
        if self.next_is("not"):
            self.take()
            return Not(self.binary(3))
        elif self.next_is("-"):
            self.take()
            return Negative(self.prefix())
        else:
            return self.indexed()

    def indexed(self) -> Expression:
        out: Expression = self.primary()
        while self.next_is("["):
            self.take()
            out = Index(out, self.expression())
            self.expect("]")
        return out

    def primary(self) -> Expression:
        token: Token = self.peek()
        if token.kind == Kind.NUMBER:
            self.take()
            return Number(token.text)
        elif token.kind == Kind.STRING:
            self.take()
            return String(token.text)
        elif self.next_is("("):
            self.take()
            inner: Expression = self.expression()
            self.expect(")")
            return inner
        elif self.next_is("["):
            self.take()
            return ListOf(self.items("]"))
        elif token.kind == Kind.NAME and token.text not in KEYWORDS:
            self.take()
            if self.next_is("("):
                self.take()
                return Call(token, self.items(")"))
            else:
                return Variable(token)
        else:
            self.report("an expression")
            return Variable(token)


def complaint(name: Token, message: str) -> Problem:
    return f"line {name.line}: {name.text} {message}"


def define(name: Token, known: Globals) -> Problem:
    if name.text in known.constants or name.text in known.arities:
        return complaint(name, "is already defined")
    else:
        return ""


def check_program(program: Program, known: Globals) -> Problem:
    for constant in program.constants:
        clash: Problem = define(constant.name, known)
        if clash != "":
            return clash
        else:
            known.constants[constant.name.text] = constant.value
    for function in program.functions:
        again: Problem = define(function.name, known)
        if again != "":
            return again
        else:
            known.arities[function.name.text] = len(function.params)
    for function in program.functions:
        problem: Problem = check_function(function, known)
        if problem != "":
            return problem
    if known.arities.get("main", 0) == 1:
        return ""
    else:
        return "expected def main with one parameter"


def check_function(function: Function, known: Globals) -> Problem:
    names: list[str] = []
    for param in function.params:
        clash: Problem = define(param, known)
        if clash != "":
            return clash
        elif param.text in names:
            return complaint(param, "is already defined")
        else:
            names.append(param.text)
    return check_block(function.body, names, Place.STRAIGHT, known)


def check_block(block: list[Statement], outer: list[str], place: Place, known: Globals) -> Problem:
    names: list[str] = list(outer)
    for statement in block:
        problem: Problem = check_statement(statement, names, place, known)
        if problem != "":
            return problem
        else:
            match statement:
                case Assign(name, _):
                    names.append(name.text)
                case Return() | While() | If() | Call():
                    pass
    return ""


def check_statement(statement: Statement, names: list[str], place: Place, known: Globals) -> Problem:
    match statement:
        case Assign(name, value):
            problem: Problem = check_expression(value, names, known)
            if problem != "":
                return problem
            elif name.text in names and place == Place.STRAIGHT:
                return complaint(name, "is assigned again outside a loop")
            else:
                return define(name, known)
        case Return(value):
            return check_expression(value, names, known)
        case While(condition, body):
            wrong: Problem = check_expression(condition, names, known)
            if wrong != "":
                return wrong
            else:
                return check_block(body, names, Place.LOOP, known)
        case If(condition, body, other):
            first: Problem = check_expression(condition, names, known)
            second: Problem = check_block(body, names, place, known)
            if first != "":
                return first
            elif second != "":
                return second
            else:
                return check_block(other, names, place, known)
        case Call():
            return check_expression(statement, names, known)


def check_expression(node: Expression, names: list[str], known: Globals) -> Problem:
    match node:
        case Number() | String():
            return ""
        case Variable(name):
            if name.text in names or name.text in known.constants:
                return ""
            else:
                return complaint(name, "is not defined")
        case Call(name, arguments):
            if name.text not in known.arities:
                return complaint(name, "is not a function")
            elif known.arities[name.text] != len(arguments):
                return complaint(name, "has the wrong number of arguments")
            else:
                return check_all(arguments, names, known)
        case ListOf(items):
            return check_all(items, names, known)
        case Index(items, count):
            return check_all([items, count], names, known)
        case Negative(value) | Not(value):
            return check_expression(value, names, known)
        case Binary(_, left, right):
            return check_all([left, right], names, known)


def check_all(nodes: list[Expression], names: list[str], known: Globals) -> Problem:
    for node in nodes:
        problem: Problem = check_expression(node, names, known)
        if problem != "":
            return problem
    return ""


def emit_program(program: Program, known: Globals) -> Code:
    code: Code = PRELUDE
    for function in program.functions:
        code += emit_function(function, known)
    return code + START


def emit_function(function: Function, known: Globals) -> Code:
    params: list[Code] = []
    for param in function.params:
        params.append(f"{param.text}_")
    return f"def {function.name.text}_({", ".join(params)}):\n{emit_block(function.body, "    ", known)}    return 0\n\n"


def emit_block(block: list[Statement], indent: Code, known: Globals) -> Code:
    if len(block) == 0:
        return f"{indent}pass\n"
    else:
        code: Code = ""
        for statement in block:
            code += indent + emit_statement(statement, indent, known)
        return code


def emit_statement(statement: Statement, indent: Code, known: Globals) -> Code:
    inner: Code = indent + "    "
    match statement:
        case Assign(name, value):
            return f"{name.text}_ = {emit(value, known)}\n"
        case Return(value):
            return f"return {emit(value, known)}\n"
        case While(condition, body):
            return f"while {emit(condition, known)} != 0:\n{emit_block(body, inner, known)}"
        case If(condition, body, other):
            return f"if {emit(condition, known)} != 0:\n{emit_block(body, inner, known)}{indent}else:\n{emit_block(other, inner, known)}"
        case Call():
            return f"{emit(statement, known)}\n"


def emit(node: Expression, known: Globals) -> Code:
    match node:
        case Number(text):
            return text
        case String(text):
            return f"string(\"{quoted(text)}\")"
        case Variable(name):
            if name.text in known.constants:
                return emit(known.constants[name.text], known)
            else:
                return f"{name.text}_"
        case Call(name, arguments):
            return f"{name.text}_({emit_all(arguments, known)})"
        case ListOf(items):
            return f"linked([{emit_all(items, known)}])"
        case Index(items, count):
            return f"index({emit(items, known)}, {emit(count, known)})"
        case Negative(value):
            return f"(-{emit(value, known)})"
        case Not(value):
            return f"int({emit(value, known)} == 0)"
        case Binary("or" | "and" as operator, left, right):
            return f"int({emit(left, known)} != 0 {operator} {emit(right, known)} != 0)"
        case Binary("/", left, right):
            return f"({emit(left, known)} // {emit(right, known)})"
        case Binary("+" | "-" | "*" | "%" as operator, left, right):
            return f"({emit(left, known)} {operator} {emit(right, known)})"
        case Binary(operator, left, right):
            return f"int({emit(left, known)} {operator} {emit(right, known)})"


def quoted(text: str) -> Code:
    code: Code = ""
    for char in text:
        code += QUOTES.get(char, char)
    return code


def emit_all(nodes: list[Expression], known: Globals) -> Code:
    out: list[Code] = []
    for node in nodes:
        out.append(emit(node, known))
    return ", ".join(out)


def main() -> ExitCode:
    with open(sys.argv[1]) as file:
        parser: Parser = Parser(Lexer(file.read()).lex())
    program: Program = parser.program()
    if parser.problem != "":
        print(parser.problem)
        return 1
    else:
        known: Globals = Globals({}, dict(BUILTINS))
        problem: Problem = check_program(program, known)
        if problem != "":
            print(problem)
            return 1
        else:
            print(emit_program(program, known))
            return 0


if __name__ == "__main__":
    sys.exit(main())
