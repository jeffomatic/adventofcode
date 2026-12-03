from collections import Counter

import util

COLOR_INDEX = {c: i for i, c in enumerate("roygbv")}
PERIOD = len(COLOR_INDEX)


def dist(a: str, b: str) -> int:
    if a == b:
        return PERIOD
    return (COLOR_INDEX[b] - COLOR_INDEX[a] + PERIOD) % PERIOD


src = util.input_str()
# src = "vrvbvg"
# src = "groovyyoyo"
# src = "roygbvroygbvroygbv"

counts = Counter(src)

res = 0
cur = "r"
while counts:
    next_ = max(counts, key=lambda c: dist(cur, c))
    res += dist(cur, next_)
    cur = next_

    counts[next_] -= 1
    if not counts[next_]:
        del counts[next_]

print(res)
