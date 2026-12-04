import util

input = util.input_str()

lines = [line.strip() for line in input.strip().splitlines()]
parsed: set[tuple[int, int]] = set()
for i, r in enumerate(lines):
    for j, c in enumerate(r):
        if c == "#":
            parsed.add((i, j))

h = len(lines)
w = len(lines[0])

rows: dict[int, list[int]] = {}
for i in range(h):
    for j in range(w):
        if (i, j) in parsed:
            row = rows.get(i)
            if row:
                row.append(j)
            else:
                rows[i] = [j]

res = 0
for i, items in rows.items():
    for x, j1 in enumerate(items):
        for j2 in items[x + 1 :]:
            size = j2 - j1
            if (i + size, j1) in parsed and (i + size, j2) in parsed:
                res += 1

print(res)
