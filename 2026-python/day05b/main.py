from abc import ABC, abstractmethod
from dataclasses import dataclass

import util


def digits_split(val: int, base: int) -> list[int]:
    """
    Return a list of digits of the given value, little-endian.
    Assumes input is positive.
    Return [0] for a zero input.
    """
    if val == 0:
        return [0]

    res: list[int] = []
    while val > 0:
        res.append(val % base)
        val //= base

    return res


def digits_merge(digits: list[int], base: int) -> int:
    """
    Combines a little-endian list of digits to an integer.
    """
    res = 0
    pos = 1
    for d in digits:
        res += pos * d
        pos *= base

    return res


class Op(ABC):
    @abstractmethod
    def apply(self, val: int) -> int:
        pass


@dataclass
class AppendOp(Op):
    operand: int

    def apply(self, val: int) -> int:
        return val * 10 + self.operand


@dataclass
class MultiplyOp(Op):
    operand: int

    def apply(self, val: int) -> int:
        return val * self.operand


@dataclass
class DivideOp(Op):
    operand: int

    def apply(self, val: int) -> int:
        return val // self.operand


@dataclass
class ReplaceOp(Op):
    from_: int
    to: int

    def apply(self, val: int) -> int:
        digits = digits_split(val, 10)
        for i in range(len(digits)):
            if digits[i] == self.from_:
                digits[i] = self.to

        return digits_merge(digits, 10)


@dataclass
class OctalOp(Op):
    def apply(self, val: int) -> int:
        return digits_merge(digits_split(val, 8), 10)


@dataclass
class BackspaceOp(Op):
    def apply(self, val: int) -> int:
        return val // 10


def parse_button(src: str) -> Op:
    # remove brackets
    src = src[1 : len(src) - 1]

    if src == "oct":
        return OctalOp()

    if src == "bksp":
        return BackspaceOp()

    if src.startswith("*"):
        return MultiplyOp(int(src[1]))

    if src.startswith("/"):
        return DivideOp(int(src[1]))

    if "->" in src:
        return ReplaceOp(int(src[0]), int(src[3]))

    return AppendOp(int(src[0]))


def parse(src: str) -> list[Op]:
    return [parse_button(s) for s in src.strip().split(" ")]


def solve(ops: list[Op]) -> set[int]:
    visited: set[int] = set()
    stack = [0]

    while stack:
        n = stack.pop()
        visited.add(n)

        for op in ops:
            next_ = op.apply(n)
            if next_ > 9999 or next_ in visited:
                continue

            stack.append(next_)

    return visited


input = util.input_str()
# input = "[9] [*9] [/2] [1->9] [oct] [bksp]"
ops = parse(input)
unique_vals = solve(ops)
res = sum(unique_vals)
print(res)
