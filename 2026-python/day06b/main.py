from collections import deque

import util

type EdgeKey = tuple[int, int]
type Coord = tuple[int, int]
type EdgeList = set[EdgeKey]
type NeighborList = dict[int, set[int]]


def edge_key(a: int, b: int) -> EdgeKey:
    return (a, b) if a <= b else (b, a)


def parse_edges(src: str) -> EdgeList:
    res: EdgeList = set()
    lines = src.strip().splitlines()
    for line in lines:
        a_str, rest = line.split("-")
        a = int(a_str)
        for b in rest.split(","):
            res.add(edge_key(a, int(b)))

    return res


def edges_to_neighbors(edges: EdgeList) -> NeighborList:
    res: NeighborList = {}
    for a, b in edges:
        res.setdefault(a, set()).add(b)
        res.setdefault(b, set()).add(a)
    return res


def distance_field(src_id: int, neighbors: NeighborList) -> dict[int, int]:
    res: dict[int, int] = {src_id: 0}
    q = deque([src_id])
    while q:
        n = q.popleft()
        d = res[n]

        for i in neighbors[n]:
            if i in res:
                continue
            res[i] = d + 1
            q.append(i)

    return res


def manhattan_circle(pos: Coord, radius: int) -> set[Coord]:
    res: set[Coord] = set()
    for i in range(radius + 1):
        res.add((pos[0] + i, pos[1] + (radius - i)))
        res.add((pos[0] + i, pos[1] - (radius - i)))
        res.add((pos[0] - i, pos[1] + (radius - i)))
        res.add((pos[0] - i, pos[1] - (radius - i)))

    return res


def candidates(
    target: int, known: dict[int, Coord], neighbors: NeighborList
) -> set[Coord]:
    first, *rest = [
        manhattan_circle(c, distance_field(i, neighbors)[target])
        for i, c in known.items()
    ]
    return first.intersection(*rest)


def locate(target: int, known: dict[int, Coord], neighbors: NeighborList) -> Coord:
    known = dict(known)  # don't modify caller input
    next_anchor = max(known) + 1

    while len(res := candidates(target, known, neighbors)) != 1:
        # Manhattan circles can overlap along line segments.
        # Find an additional reference position to narrow it down.
        anchor_candidates = candidates(next_anchor, known, neighbors)
        if len(anchor_candidates) == 1:
            known[next_anchor] = anchor_candidates.pop()

        next_anchor += 1

    return res.pop()


input_ = util.input_str()
coords: dict[int, Coord] = {
    1: (47, 30),
    2: (29, 59),
    3: (56, 35),
}
target = 2026

# input_ = """
# 7-8
# 6-9,8
# 1-4,6
# 5-7,6,2
# 9-2,4
# 3-1
# 8-3
# """
# coords: dict[int, tuple[int, int]] = {
#     1: (11, 20),
#     2: (10, 22),
#     3: (12, 20),
# }
# target = 7

edges = parse_edges(input_)
neighbors = edges_to_neighbors(edges)
res = locate(target, coords, neighbors)

print(f"{res[0]},{res[1]}")
