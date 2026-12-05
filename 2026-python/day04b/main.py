from functools import reduce

import util

ALPHABET = "roygbv"


def split_chunks(src: str, size: int) -> list[str]:
    return [src[i : i + size] for i in range(0, len(src), size)]


def match(a: str, b: str) -> str | None:
    """
    Does a wilcard match against a and b. Returns None if no match is possible.
    Otherwise, returns a pattern that applies any necessary constraints to the
    original wildcards.

    We assume a is at least as long as b.
    """
    res = ""
    for i in range(len(b)):
        if a[i] == b[i]:
            res += a[i]
        elif a[i] == "?":
            res += b[i]
        elif b[i] == "?":
            res += a[i]
        else:
            return None

        res += a[len(b) :]

    return res


def try_pattern(pattern: str, candidates: list[str]) -> bool:
    for c in candidates:
        res = match(pattern, c)
        if res is None:
            return False
        pattern = res

    return True


def solve(barcode: str) -> int:
    """
    Find a minimal pattern that, when repeated, fits the given pattern
    """
    for n in range(1, len(barcode) + 1):
        chunks = split_chunks(barcode, n)
        if try_pattern(chunks[0], chunks[1:]):
            return n

    raise RuntimeError("could not solve")


# input = """
# rro??
# ?g
# ?g???
# ??r?????
# ??g?
# ??
# yy?v?o
# ???v
# b?g??
# ?y??v?or
# ????r?o
# ??
# ?????
# ?r??v?r
# """
input = util.input_str()

barcode = reduce(lambda accum, s: accum + s, input.strip().splitlines())
res = solve(barcode)
print(res)
