from functools import reduce

import util

freq: dict[int, int] = {}
for line in util.input_lines("./input"):
    n = int(line)
    freq[n] = freq.get(n, 0) + 1

ordered = sorted(freq.items(), key=lambda i: i[1], reverse=True)
res = reduce(lambda accum, n: accum * n[0], ordered[:3], 1)

print(res)
