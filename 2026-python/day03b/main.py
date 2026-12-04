import util

input = util.input_str()
# input = """
# #..#..#
# .......
# .......
# #..#..#
# .......
# .......
# #..#..#
# """
# input = """
# ....#..
# .......
# #......
# .......
# ......#
# .......
# ..#....
# """
# input = """
# #.###
# .##.#
# ##.##
# .#.#.
# .##.#
# """
# input = """
# #######
# #######
# #######
# #######
# #######
# #######
# #######
# """

lines = [line.strip() for line in input.strip().splitlines()]
map_list: list[tuple[int, int]] = []
map_set: set[tuple[int, int]] = set()
for i, r in enumerate(lines):
    for j, c in enumerate(r):
        if c == "#":
            map_list.append((i, j))
            map_set.add((i, j))

h = len(lines)
w = len(lines[0])

res = 0
for i1, j1 in map_list:
    for i2 in range(i1, h):
        for j2 in range(j1 + 1, w):
            if (i2, j2) in map_set:
                di = i2 - i1
                dj = j2 - j1

                if (i1 + dj, j1 - di) in map_set and (i2 + dj, j2 - di) in map_set:
                    res += 1

print(res)
