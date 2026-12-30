from dataclasses import dataclass
from typing import Any
import operator as op

# mic2py nodes
# by las-r

# constants
UNOPS = {
    "-": op.neg, "~": op.inv,
    "!": lambda a: int(a == 0)
}
BINOPS = {
    "+": op.add, "-": op.sub, "*": op.mul, "/": op.truediv,
    "%": op.mod, "&": op.and_, "|": op.or_, "^": op.xor,
    "==": lambda a, b: int(a == b),
    "!=": lambda a, b: int(a != b),
    ">=": lambda a, b: int(a >= b),
    "<=": lambda a, b: int(a <= b),
    ">": lambda a, b: int(a > b),
    "<": lambda a, b: int(a < b),
}

# literal node
@dataclass
class LiteralNode:
    value: Any

# variable nodes
@dataclass
class VariableNode:
    name: str

@dataclass
class AssignNode:
    name: str
    expr: Any

# operation nodes
@dataclass
class UnaryOpNode:
    op: str
    a: Any

@dataclass
class BinaryOpNode:
    a: Any
    op: str
    b: Any

# array nodes
@dataclass
class ArrayNode:
    items: list[Any]

@dataclass
class IndexNode:
    arr: Any
    idx: Any

@dataclass
class IndexAssignNode:
    arr: Any
    idx: Any
    val: Any

# control flow nodes
@dataclass
class IfNode:
    cond: Any
    body: list[Any]
    ebody: list[Any]

@dataclass
class WhileNode:
    cond: Any
    body: list[Any]

@dataclass
class BreakNode:
    pass

# function nodes
@dataclass
class FunctionNode:
    name: str
    params: list[str]
    body: list[Any]

@dataclass
class CallNode:
    name: str
    args: list[Any]

@dataclass
class ReturnNode:
    expr: Any

# import nodes
@dataclass
class ImportNode:
    path: Any