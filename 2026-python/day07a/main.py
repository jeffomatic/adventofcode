import re
from dataclasses import dataclass

import util

type Vec = tuple[int, int]


@dataclass
class AtInstruction:
    key: str
    pos: Vec


@dataclass
class RelativeInstruction:
    key: str
    anchor: str
    delta: Vec


@dataclass
class BetweenInstruction:
    key: str
    a: str
    b: str


type Instruction = AtInstruction | RelativeInstruction | BetweenInstruction


def parse_single(src: str) -> Instruction:
    m = re.prefixmatch(r"(\w+) is at (\d+),(\d+)", src)
    if m:
        key = m.group(1)
        x = int(m.group(2))
        y = int(m.group(3))
        return AtInstruction(key, (x, y))

    m = re.prefixmatch(r"(\w+) is (\+|\-)(\d+),(\+|\-)(\d+) from (\w+)", src)
    if m:
        key = m.group(1)
        sx = 1 if m.group(2) == "+" else -1
        dx = sx * int(m.group(3))
        sy = 1 if m.group(4) == "+" else -1
        dy = sy * int(m.group(5))
        anchor = m.group(6)
        return RelativeInstruction(key=key, anchor=anchor, delta=(dx, dy))

    m = re.prefixmatch(r"(\w+) is between (\w+) and (\w+)", src)
    if m:
        key = m.group(1)
        a = m.group(2)
        b = m.group(3)
        return BetweenInstruction(key=key, a=a, b=b)

    raise RuntimeError(f"cannot parse {src}")


def parse(src: str) -> list[Instruction]:
    return [parse_single(line) for line in src.strip().splitlines()]


def vec_add(a: Vec, b: Vec) -> Vec:
    return (a[0] + b[0], a[1] + b[1])


def vec_avg(a: Vec, b: Vec) -> Vec:
    return ((a[0] + b[0]) // 2, (a[1] + b[1]) // 2)


def solve(ins: list[Instruction]) -> Vec:
    pos_by_key: dict[str, Vec] = {}

    while pos_by_key.get("SHOVEL") is None:
        for i in ins:
            if i.key in pos_by_key:
                continue

            match i:
                case AtInstruction(key, coord):
                    # print(f"{key} = {coord}")
                    pos_by_key[key] = coord
                case RelativeInstruction(key, anchor, delta):
                    p = pos_by_key.get(anchor)
                    if p is None:
                        continue
                    # print(f"{key} = {p} + {delta}")
                    pos_by_key[key] = vec_add(p, delta)
                case BetweenInstruction(key, a, b):
                    p1 = pos_by_key.get(a)
                    p2 = pos_by_key.get(b)
                    if p1 is None or p2 is None:
                        continue
                    # print(f"{key} = ({p1} {p2} / 2)")
                    pos_by_key[key] = vec_avg(p1, p2)

    return pos_by_key["SHOVEL"]


input_ = util.input_str()
# input_ = """
# A is at 10606,13707
# B is +17,-161 from A
# C is -91,+60 from D
# E is at 10379,13888
# G is +0,-0 from H
# SHOVEL is between F and C
# F is at 9960,13817
# D is between E and B
# """

ins = parse(input_)
res = solve(ins)
print(f"{res[0]},{res[1]}")
