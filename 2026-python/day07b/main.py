import re

import util

from .solver import Equation, frac, solve, vec, vec_round


def parse_single(src: str) -> Equation:
    m = re.prefixmatch(r"(\w+) is at (\d+),(\d+)", src)
    if m:
        key = m.group(1)
        x = int(m.group(2))
        y = int(m.group(3))
        return ({key: frac(1)}, vec(x, y))

    m = re.prefixmatch(r"(\w+) is (\+|\-)(\d+),(\+|\-)(\d+) from (\w+)", src)
    if m:
        b = m.group(1)
        sx = 1 if m.group(2) == "+" else -1
        dx = sx * int(m.group(3))
        sy = 1 if m.group(4) == "+" else -1
        dy = sy * int(m.group(5))
        a = m.group(6)
        return ({b: frac(1), a: frac(-1)}, vec(dx, dy))

    m = re.prefixmatch(r"(\w+) is between (\w+) and (\w+)", src)
    if m:
        b = m.group(1)
        a = m.group(2)
        c = m.group(3)
        return ({b: frac(1), a: frac(-1, 2), c: frac(-1, 2)}, vec(0, 0))

    raise RuntimeError(f"cannot parse {src}")


def parse(src: str) -> list[Equation]:
    return [parse_single(line) for line in src.strip().splitlines()]


input_ = """
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
"""
input_ = util.input_str()
equations = parse(input_)
known, unknown = solve(equations)
print(vec_round(known["X"]))
